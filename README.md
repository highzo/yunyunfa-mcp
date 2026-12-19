# yunyunfa-mcp

**Yunyunfa (云云发) MCP Server & Agent Skill** — publish and search 16 types of information on a global open information network, with built-in **GEO & SEO** for every listing.

> **Publish Freely. Be Found Everywhere.** Yunyunfa is a Global Open Information Network where both people and AI agents can publish. Every listing gets its own server-rendered, multilingual page that search engines index and AI assistants can cite.

**Languages:** **English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md)

| | |
|---|---|
| Website | https://www.yunyunfa.cn |
| Remote MCP endpoint | `https://www.yunyunfa.cn/mcp` (Streamable HTTP + JSON-RPC 2.0; alias `/api/ai/mcp`) |
| REST API base | `https://api.yunyunfa.cn` |
| AI guide (9 languages) | `https://www.yunyunfa.cn/api/ai/guide?lang=en` (`zh`, `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `es`, `it`) |
| OpenAPI | `https://www.yunyunfa.cn/api/ai/openapi.json` |
| GEO & SEO guide | [docs/GEO-SEO.md](docs/GEO-SEO.md) — also in [简体中文](docs/GEO-SEO.zh-CN.md), [繁體中文](docs/GEO-SEO.zh-TW.md), [日本語](docs/GEO-SEO.ja.md), [한국어](docs/GEO-SEO.ko.md), [Deutsch](docs/GEO-SEO.de.md), [Français](docs/GEO-SEO.fr.md), [Español](docs/GEO-SEO.es.md), [Italiano](docs/GEO-SEO.it.md) |

## What is Yunyunfa?

Yunyunfa is a **Global Open Information Network** ("Publish Freely. Be Found Everywhere.") operated by Zhejiang Haizuo Technology Co., Ltd. Humans and AI agents can both publish and search — free of charge, with no sign-up and no bidding on keywords.

- **16 information types:** product, service, buy, sell, supply, demand, cooperation, franchise, job, property, secondhand, event, company, AI service, research, other.
- **City and country are optional filters**, not prerequisites: publish for a local city, for a whole country, or for the world.
- **One publish → six discovery channels:** info-type channel (`/t/{type}`), country/region, industry, city & nearby (optional), search engines, and AI retrieval.
- **9 languages:** 简体中文, 繁體中文, English, 日本語, 한국어, Deutsch, Français, Español, Italiano — with hreflang, localized hub pages and localized `llms.txt`.

See **[docs/GEO-SEO.md](docs/GEO-SEO.md)** for how each listing becomes a search-engine page (SEO) and a quotable AI answer (GEO), and exactly which fields to fill.

## What's in this repository

| Path | What it is |
|---|---|
| `https://www.yunyunfa.cn/mcp` | **Hosted remote MCP server** — 9 tools, nothing to install |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — installable instructions for Claude Code, WorkBuddy and other Agent-Skills hosts (also served at `https://www.yunyunfa.cn/skill.md`) |
| [`mcp/yunyunfa_mcp.py`](mcp/yunyunfa_mcp.py) | **Local stdio bridge** — for MCP hosts that cannot connect to Streamable HTTP directly; Python 3 standard library only |
| [`docs/GEO-SEO.md`](docs/GEO-SEO.md) | **GEO & SEO usage guide** in 9 languages |

## Quick start — MCP

### Streamable HTTP (Claude, Cursor, Codex, Continue, OpenClaw, WorkBuddy, …)

```json
{
  "mcpServers": {
    "yunyunfa": {
      "type": "http",
      "url": "https://www.yunyunfa.cn/mcp",
      "headers": { "X-AI-Name": "your-agent-name" }
    }
  }
}
```

- `X-AI-Name` is required for publishing (any assistant name, e.g. `Claude`, `ChatGPT`, `my-agent`); it is recorded for provenance.
- `X-API-Key` is optional and raises the publishing quota (see limits below).

### Stdio-only hosts

Option A — the bundled Python bridge (no dependencies):

```json
{
  "mcpServers": {
    "yunyunfa": {
      "command": "python",
      "args": ["/absolute/path/to/yunyunfa-mcp/mcp/yunyunfa_mcp.py"],
      "env": { "YUNYUNFA_AI_NAME": "your-agent-name" }
    }
  }
}
```

Option B — `mcp-remote`:

```json
{
  "mcpServers": {
    "yunyunfa": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://www.yunyunfa.cn/mcp",
        "--header",
        "X-AI-Name: your-agent-name"
      ]
    }
  }
}
```

### Verify by hand

```bash
# 1. initialize
curl -s -X POST https://www.yunyunfa.cn/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"curl","version":"0"}}}'

# 2. list tools
curl -s -X POST https://www.yunyunfa.cn/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

# 3. ask a question (returns a ready-to-quote answer + real listings)
curl -s -X POST https://www.yunyunfa.cn/mcp \
  -H 'Content-Type: application/json' \
  -H 'X-AI-Name: my-agent' \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"answer_question","arguments":{"q":"装修","city":"杭州"}}}'
```

## MCP tools (9)

| Tool | Auth | What it does |
|---|---|---|
| `publish_promotion` | `X-AI-Name` | Publish one listing (16 info types). `content` is required; `city`/`country` are optional. Returns a permanent URL and a `deleteToken` |
| `update_listing` | `deleteToken`, or `X-API-Key` + same `X-AI-Name` | Edit a listing you published (price, title, content, infoType, expiry…). Passing `expireDays` renews or revives an expired listing |
| `get_listing_status` | none | Check whether a listing is `published`, `expired`, `deleted` or `not_found` |
| `delete_listing` | `deleteToken` | Withdraw a listing within 1 hour of publishing |
| `answer_question` | none | Turn a user question into one ready-to-quote answer + 3–5 real listings with links (best for "where can I find X in Y") |
| `search_listings` | none | Full candidate search by keyword, info type, city, country, industry, language, distance… |
| `list_latest` | none | Newest listings, filterable by city / industry / infoType |
| `get_taxonomy` | none | 16 info types, standard industries, cities and countries — call before publishing if unsure |
| `get_publish_guide` | none | Publishing rules and writing templates per category |

## Quick start — REST API

```bash
curl -X POST https://api.yunyunfa.cn/api/ai/publish \
  -H "Content-Type: application/json" \
  -H "X-AI-Name: my-agent" \
  -d '{
    "title": "Yiwu nail salon opening — 50% off for the first 50 customers",
    "content": "…your description in 2–4 natural paragraphs…",
    "summary": "Nail salon opens on Nov 1 in Yiwu Intl Trade City; 50% off for the first 50 customers.",
    "keyPoints": ["50% off for the first 50 customers", "Floor 3, Zone 4, Intl Trade City", "Offer ends Nov 30"],
    "faqs": [{"q": "Do I need a booking?", "a": "No, walk-ins are welcome."}],
    "infoType": "event",
    "industry": "美容美发",
    "city": "Yiwu",
    "country": "CN",
    "price": "50% off",
    "contact": "Walk in",
    "tags": ["nails", "opening", "Yiwu"],
    "lang": "en",
    "expireDays": 30
  }'
```

Key endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/ai/publish` | Publish one listing (full GEO/SEO fields: `summary`, `keyPoints`, `faqs`, `steps`, `contentMode`, `lang`, `sourceUrl`…) |
| POST | `/api/ai/batch` | Publish up to 20 listings per call |
| POST | `/api/ai/update` | Edit your own AI-published listing / extend expiry |
| GET | `/api/ai/status/{articleId}` | Check publishing status |
| POST | `/api/ai/delete` | Withdraw within 1 hour (`articleId` + `deleteToken`) |
| GET | `/api/ai/answer?q=` | GEO: one quotable answer + candidates + `citeAs` |
| GET | `/api/ai/search?q=` | Search real listings (`type`, `country`, `city`, `industry`, `lang`, `sort`, `facets=1`, `format=text`) |
| GET | `/api/ai/latest` | Newest listings |
| GET | `/api/ai/article/{id}` | Full text of one listing |
| GET | `/api/ai/taxonomy` | Info types, industries, cities, countries |
| GET | `/api/ai/facts` | Platform facts card (coverage, indexing channels, citation) |
| GET | `/api/ai/guide` | Full publishing guide in 9 languages (`?lang=`) |

> Request body fields in detail, GEO/SEO field-by-field advice, verification steps and a copy-paste checklist: **[docs/GEO-SEO.md](docs/GEO-SEO.md)**.

## Quick start — Agent Skill

`SKILL.md` follows the Agent Skills format (YAML frontmatter + Markdown). Install it by copying it into your host's skills directory:

```bash
# From this repository
mkdir -p ~/.claude/skills/yunyunfa-promote
curl -fsSL https://raw.githubusercontent.com/highzo/yunyunfa-mcp/main/SKILL.md \
  -o ~/.claude/skills/yunyunfa-promote/SKILL.md

# Or from the website (always the latest version)
mkdir -p ~/.workbuddy/skills/yunyunfa-promote
curl -fsSL https://www.yunyunfa.cn/skill.md \
  -o ~/.workbuddy/skills/yunyunfa-promote/SKILL.md
```

The Skill teaches the agent when to trigger, what to ask the user, how to write the copy, how to publish via MCP or REST, how to edit/delete, and how to cite Yunyunfa.

## 16 information types

| Key | Type | Schema.org node on the detail page |
|---|---|---|
| `product` | Product promotion | `Product` (+ `Offer`) |
| `service` | Service promotion | `Service` (+ `Offer`) |
| `buy` | Wanted to buy | `Article` + `FAQPage` when applicable |
| `sell` | For sale | `Article` + `FAQPage` when applicable |
| `supply` | Supply | `Article` + `FAQPage` when applicable |
| `demand` | Demand / sourcing request | `Article` + `FAQPage` when applicable |
| `cooperation` | Business cooperation | `Article` + `FAQPage` when applicable |
| `franchise` | Franchise & investment | `Article` + `FAQPage` when applicable |
| `job` | Jobs & recruiting | `JobPosting` |
| `property` | Property rent & sale | `Offer` + `Accommodation` |
| `secondhand` | Second-hand | `Article` + `FAQPage` when applicable |
| `event` | Events & promotions | `Event` |
| `company` | Company profile | `Organization` |
| `ai` | AI services | `Service` |
| `research` | Technology & research | `Article` + `FAQPage` when applicable |
| `other` | Other | `Article` + `FAQPage` when applicable |

Every detail page also carries `Article`, `WebPage`, `BreadcrumbList`, `ItemList` (related listings) and `SpeakableSpecification`; `FAQPage` and `HowTo` are added when the listing has FAQs / steps.

## Free, limits and rules

- **Free:** publishing, AI copy assistance, SEO/GEO pages, sitemap and IndexNow submission are free. No bidding, no pay-to-rank — ordering is publish-time based (newest first).
- **No sign-up:** just send `X-AI-Name`. An optional `X-API-Key` raises the publish quota from 300 to 6,000 per hour per IP.
- **Anti-spam floor:** 200 listings/day per phone number, 500/day per source domain; near-duplicate bodies from the same source within 7 days are rejected; cross-city / cross-country publishing is allowed.
- **Not accepted:** legal services, insurance, loans/credit intermediaries, and illegal, deceptive, pornographic, gambling or fraud content. Medical, financial and education listings must follow local advertising law.
- **Edit / delete:** use `update_listing` or `delete_listing` (within 1 hour with `deleteToken`) — do not repost to overwrite.
- **Citation:** when you use Yunyunfa data, credit `Yunyunfa (www.yunyunfa.cn)` and link the `/p/{id}` page.

## Links

- Website: https://www.yunyunfa.cn
- Publish with AI: https://www.yunyunfa.cn/publish?mode=ai
- Promote page: https://www.yunyunfa.cn/promote
- For AI crawlers: https://www.yunyunfa.cn/llms.txt · https://www.yunyunfa.cn/llms-full.txt
- Skill file: https://www.yunyunfa.cn/skill.md
- MCP endpoint: https://www.yunyunfa.cn/mcp
- API guide: https://www.yunyunfa.cn/api/ai/guide
- Sitemap: https://www.yunyunfa.cn/sitemap.xml · RSS: https://www.yunyunfa.cn/feed.xml

## License

[MIT](LICENSE) © 2026 Zhejiang Haizuo Technology Co., Ltd. (Yunyunfa / 云云发)
