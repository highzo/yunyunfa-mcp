#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""yunyunfa_mcp.py — local stdio <-> Streamable HTTP bridge for the Yunyunfa MCP server.

Use this only when your MCP host supports stdio servers but not remote Streamable HTTP.
It forwards newline-delimited JSON-RPC 2.0 messages from stdin to
https://www.yunyunfa.cn/mcp and prints the responses to stdout.

Configuration (environment variables):
  YUNYUNFA_AI_NAME   Agent name sent as X-AI-Name (required for publishing). Default: yunyunfa-mcp-bridge
  YUNYUNFA_API_KEY   Optional trusted API key, sent as X-API-Key (higher rate limit).
  YUNYUNFA_AI_MODEL  Optional model name, sent as X-AI-Model.
  YUNYUNFA_MCP_URL   Override the endpoint. Default: https://www.yunyunfa.cn/mcp

Dependencies: Python 3.8+ standard library only.

Example MCP host config:
  {
    "mcpServers": {
      "yunyunfa": {
        "command": "python",
        "args": ["/absolute/path/to/mcp/yunyunfa_mcp.py"],
        "env": { "YUNYUNFA_AI_NAME": "my-agent" }
      }
    }
  }
"""

import json
import os
import sys
import urllib.error
import urllib.request

DEFAULT_URL = "https://www.yunyunfa.cn/mcp"
TIMEOUT = 90


def _log(msg):
    sys.stderr.write("[yunyunfa-mcp] %s\n" % msg)
    sys.stderr.flush()


class Bridge:
    def __init__(self):
        self.url = os.environ.get("YUNYUNFA_MCP_URL") or DEFAULT_URL
        self.ai_name = os.environ.get("YUNYUNFA_AI_NAME") or "yunyunfa-mcp-bridge"
        self.api_key = os.environ.get("YUNYUNFA_API_KEY") or ""
        self.ai_model = os.environ.get("YUNYUNFA_AI_MODEL") or ""
        self.session_id = ""

    def _headers(self):
        h = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "X-AI-Name": self.ai_name,
        }
        if self.api_key:
            h["X-API-Key"] = self.api_key
        if self.ai_model:
            h["X-AI-Model"] = self.ai_model
        if self.session_id:
            h["Mcp-Session-Id"] = self.session_id
        return h

    def forward(self, message):
        """POST one JSON-RPC message to the remote MCP endpoint.

        Returns the parsed JSON response, or None for notifications / empty replies.
        """
        body = json.dumps(message, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(self.url, data=body, headers=self._headers(), method="POST")
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            sid = resp.headers.get("Mcp-Session-Id")
            if sid:
                self.session_id = sid
            ctype = (resp.headers.get("Content-Type") or "").lower()
            raw = resp.read().decode("utf-8", "replace")
        if not raw.strip():
            return None
        if "text/event-stream" in ctype:
            # Streamable HTTP may answer with SSE; take the last JSON "data:" payload.
            last = None
            for line in raw.splitlines():
                line = line.strip()
                if line.startswith("data:"):
                    data = line[5:].strip()
                    if data and data != "[DONE]":
                        try:
                            last = json.loads(data)
                        except ValueError:
                            pass
            return last
        try:
            return json.loads(raw)
        except ValueError:
            _log("non-JSON response: %s" % raw[:300])
            return None


def _write(obj):
    data = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    sys.stdout.buffer.write(data + b"\n")
    sys.stdout.buffer.flush()


def main():
    bridge = Bridge()
    for line in sys.stdin.buffer:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line.decode("utf-8"))
        except ValueError as e:
            _log("invalid JSON from stdin: %s" % e)
            continue
        if isinstance(msg, list):
            # JSON-RPC batch: forward each item, collect responses.
            out = []
            for item in msg:
                try:
                    r = bridge.forward(item)
                    if r is not None:
                        out.append(r)
                except Exception as e:  # noqa: BLE001
                    if isinstance(item, dict) and "id" in item:
                        out.append({"jsonrpc": "2.0", "id": item.get("id"),
                                    "error": {"code": -32603, "message": str(e)}})
            if out:
                _write(out)
            continue
        msg_id = msg.get("id") if isinstance(msg, dict) else None
        try:
            resp = bridge.forward(msg)
        except urllib.error.HTTPError as e:
            detail = ""
            try:
                detail = e.read().decode("utf-8", "replace")[:500]
            except Exception:  # noqa: BLE001
                pass
            _log("HTTP %s from MCP endpoint: %s" % (e.code, detail))
            if msg_id is not None:
                _write({"jsonrpc": "2.0", "id": msg_id,
                        "error": {"code": -32603, "message": "upstream HTTP %s: %s" % (e.code, detail)}})
            continue
        except Exception as e:  # noqa: BLE001
            _log("request failed: %s" % e)
            if msg_id is not None:
                _write({"jsonrpc": "2.0", "id": msg_id,
                        "error": {"code": -32603, "message": "upstream request failed: %s" % e}})
            continue
        if resp is not None:
            _write(resp)


if __name__ == "__main__":
    main()
