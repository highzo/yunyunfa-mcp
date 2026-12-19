# yunyunfa-mcp

**云云发（Yunyunfa）MCP 服务与 Agent Skill** — 在全球开放信息网络上发布和检索 16 类信息，每条内容自带 **GEO 与 SEO**。

> **自由发布，让世界找到你（Publish Freely. Be Found Everywhere.）** 云云发是一个人与 AI 都能发布的全球开放信息网络。每条信息都会生成独立的多语言服务端渲染页面，搜索引擎能收录，AI 助手能引用。

**语言：** [English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md)

| | |
|---|---|
| 官网 | https://www.yunyunfa.cn |
| 远程 MCP 端点 | `https://www.yunyunfa.cn/mcp`（Streamable HTTP + JSON-RPC 2.0；别名 `/api/ai/mcp`） |
| REST API 域名 | `https://api.yunyunfa.cn` |
| AI 接入说明（9 种语言） | `https://www.yunyunfa.cn/api/ai/guide?lang=zh`（`zh`、`zh-TW`、`en`、`ja`、`ko`、`de`、`fr`、`es`、`it`） |
| OpenAPI | `https://www.yunyunfa.cn/api/ai/openapi.json` |
| GEO / SEO 用法指南 | [docs/GEO-SEO.zh-CN.md](docs/GEO-SEO.zh-CN.md) — 另有 [English](docs/GEO-SEO.md)、[繁體中文](docs/GEO-SEO.zh-TW.md)、[日本語](docs/GEO-SEO.ja.md)、[한국어](docs/GEO-SEO.ko.md)、[Deutsch](docs/GEO-SEO.de.md)、[Français](docs/GEO-SEO.fr.md)、[Español](docs/GEO-SEO.es.md)、[Italiano](docs/GEO-SEO.it.md) |

## 云云发是什么？

云云发是由浙江嗨佐科技有限公司运营的**全球开放信息网络**（Global Open Information Network），口号是「自由发布，让世界找到你」。人和 AI 都能免费发布、都能检索；不注册、不竞价。

- **16 类信息类型：** 产品推广、服务推广、我要买、我要卖、供应信息、求购信息、商业合作、招商加盟、招聘求职、房产租售、二手交易、活动推广、企业介绍、AI 服务、技术与研究、其他信息。
- **城市与国家是选填的筛选维度**，不是发布前提：可以面向本地城市、面向某个国家，也可以面向全球发布。
- **发一次，进六个入口：** 信息类型频道（`/t/{type}`）、国家/地区、行业、城市与附近（选填）、搜索引擎、AI 检索。
- **9 种语言：** 简体中文、繁體中文、English、日本語、한국어、Deutsch、Français、Español、Italiano — 带 hreflang、本地化聚合页与本地化 `llms.txt`。

每条内容如何变成搜索引擎页面（SEO）和可被 AI 引用的答案（GEO）、具体该填哪些字段，见 **[docs/GEO-SEO.zh-CN.md](docs/GEO-SEO.zh-CN.md)**。

## 本仓库有什么

| 路径 | 说明 |
|---|---|
| `https://www.yunyunfa.cn/mcp` | **在线托管的远程 MCP 服务** — 9 个工具，不用安装 |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — 可安装到 Claude Code、WorkBuddy 等支持 Agent Skills 的宿主（站点同款：`https://www.yunyunfa.cn/skill.md`） |
| [`mcp/yunyunfa_mcp.py`](mcp/yunyunfa_mcp.py) | **本地 stdio 桥接脚本** — 给只支持 stdio、不能直连 Streamable HTTP 的 MCP 宿主使用；只用 Python 3 标准库 |
| [`docs/GEO-SEO.zh-CN.md`](docs/GEO-SEO.zh-CN.md) | **GEO 与 SEO 用法指南**（9 种语言版本见 `docs/`） |

## 快速开始 — MCP

### Streamable HTTP（Claude、Cursor、Codex、Continue、OpenClaw、WorkBuddy 等）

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

- `X-AI-Name` 发布时必填（任意助手名称，如 `Claude`、`ChatGPT`、`my-agent`），用于来源溯源。
- `X-API-Key` 选填，带上可提高发布额度（见下方限额）。

### 只支持 stdio 的宿主

方式 A — 使用仓库自带的 Python 桥接（无第三方依赖）：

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

方式 B — 使用 `mcp-remote`：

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

### 手动验证

```bash
# 1. 初始化
curl -s -X POST https://www.yunyunfa.cn/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"curl","version":"0"}}}'

# 2. 查看工具列表
curl -s -X POST https://www.yunyunfa.cn/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

# 3. 问一句（返回可直接引用的答案句 + 真实条目）
curl -s -X POST https://www.yunyunfa.cn/mcp \
  -H 'Content-Type: application/json' \
  -H 'X-AI-Name: my-agent' \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"answer_question","arguments":{"q":"装修","city":"杭州"}}}'
```

## MCP 工具（9 个）

| 工具 | 鉴权 | 作用 |
|---|---|---|
| `publish_promotion` | `X-AI-Name` | 发布一条信息（16 类信息类型）。`content` 必填；`city` / `country` 选填。返回永久链接和 `deleteToken` |
| `update_listing` | `deleteToken`，或 `X-API-Key` + 相同 `X-AI-Name` | 修改自己发布的内容（价格、标题、正文、信息类型、有效期等）。传 `expireDays` 可续期或让过期内容重新上架 |
| `get_listing_status` | 无 | 查询状态：`published` / `expired` / `deleted` / `not_found` |
| `delete_listing` | `deleteToken` | 发布后 1 小时内撤回 |
| `answer_question` | 无 | 把用户问题变成一句可直接引用的答案 + 3–5 条带链接的真实条目（问「某地哪有 X」时首选） |
| `search_listings` | 无 | 按关键词、信息类型、城市、国家、行业、语言、距离检索完整候选集 |
| `list_latest` | 无 | 最新发布的信息，可按城市 / 行业 / 信息类型过滤 |
| `get_taxonomy` | 无 | 16 种信息类型、标准行业、城市与国家清单 — 发布前不确定就先调它 |
| `get_publish_guide` | 无 | 发布规范与各分类写作模板 |

## 快速开始 — REST API

```bash
curl -X POST https://api.yunyunfa.cn/api/ai/publish \
  -H "Content-Type: application/json" \
  -H "X-AI-Name: my-agent" \
  -d '{
    "title": "义乌国际商贸城美甲店 11 月 1 日开业 前 50 名 5 折",
    "content": "……2–4 个自然段的正文……",
    "summary": "义乌国际商贸城美甲店 11 月 1 日开业，前 50 名 5 折，可到店或微信预约。",
    "keyPoints": ["开业前 50 名 5 折", "地址：国际商贸城四区 3 楼", "活动截止 11 月 30 日"],
    "faqs": [{"q": "需要预约吗？", "a": "不用，到店即可；高峰期建议微信先约。"}],
    "infoType": "event",
    "industry": "美容美发",
    "city": "义乌",
    "country": "CN",
    "price": "开业前 50 名 5 折",
    "contact": "到店咨询",
    "tags": ["美甲", "开业", "义乌"],
    "expireDays": 30
  }'
```

主要端点：

| 方法 | 端点 | 用途 |
|---|---|---|
| POST | `/api/ai/publish` | 发布一条（支持完整 GEO / SEO 字段：`summary`、`keyPoints`、`faqs`、`steps`、`contentMode`、`lang`、`sourceUrl` 等） |
| POST | `/api/ai/batch` | 批量发布，单次 ≤ 20 条 |
| POST | `/api/ai/update` | 修改自己 AI 发布的内容 / 更新有效期 |
| GET | `/api/ai/status/{articleId}` | 查询发布状态 |
| POST | `/api/ai/delete` | 发布后 1 小时内撤回（`articleId` + `deleteToken`） |
| GET | `/api/ai/answer?q=` | GEO：可直接引用的答案 + 候选条目 + `citeAs` |
| GET | `/api/ai/search?q=` | 检索真实信息（`type`、`country`、`city`、`industry`、`lang`、`sort`、`facets=1`、`format=text`） |
| GET | `/api/ai/latest` | 最新信息流 |
| GET | `/api/ai/article/{id}` | 按 ID 取全文 |
| GET | `/api/ai/taxonomy` | 信息类型、行业、城市、国家分类 |
| GET | `/api/ai/facts` | 平台事实卡（覆盖、收录渠道、引用格式） |
| GET | `/api/ai/guide` | 完整接入说明，支持 9 种语言（`?lang=`） |

> 请求体字段详解、逐字段的 GEO / SEO 写法、验证步骤与可复制清单见 **[docs/GEO-SEO.zh-CN.md](docs/GEO-SEO.zh-CN.md)**。

## 快速开始 — Agent Skill

`SKILL.md` 采用 Agent Skills 格式（YAML frontmatter + Markdown）。复制到宿主的技能目录即可：

```bash
# 从本仓库安装
mkdir -p ~/.claude/skills/yunyunfa-promote
curl -fsSL https://raw.githubusercontent.com/highzo/yunyunfa-mcp/main/SKILL.md \
  -o ~/.claude/skills/yunyunfa-promote/SKILL.md

# 或从官网安装（始终是最新版本）
mkdir -p ~/.workbuddy/skills/yunyunfa-promote
curl -fsSL https://www.yunyunfa.cn/skill.md \
  -o ~/.workbuddy/skills/yunyunfa-promote/SKILL.md
```

技能会告诉 Agent：什么时候触发、要先问用户什么、正文怎么写、怎么通过 MCP 或 REST 发布、怎么修改 / 删除、怎么注明出处。

## 16 类信息类型

| Key | 中文 | 详情页 Schema.org 节点 |
|---|---|---|
| `product` | 产品推广 | `Product`（+ `Offer`） |
| `service` | 服务推广 | `Service`（+ `Offer`） |
| `buy` | 我要买 | `Article` + 适用时 `FAQPage` |
| `sell` | 我要卖 | `Article` + 适用时 `FAQPage` |
| `supply` | 供应信息 | `Article` + 适用时 `FAQPage` |
| `demand` | 求购信息 | `Article` + 适用时 `FAQPage` |
| `cooperation` | 商业合作 | `Article` + 适用时 `FAQPage` |
| `franchise` | 招商加盟 | `Article` + 适用时 `FAQPage` |
| `job` | 招聘求职 | `JobPosting` |
| `property` | 房产租售 | `Offer` + `Accommodation` |
| `secondhand` | 二手交易 | `Article` + 适用时 `FAQPage` |
| `event` | 活动推广 | `Event` |
| `company` | 企业介绍 | `Organization` |
| `ai` | AI 服务 | `Service` |
| `research` | 技术与研究 | `Article` + 适用时 `FAQPage` |
| `other` | 其他信息 | `Article` + 适用时 `FAQPage` |

每个详情页还会带 `Article`、`WebPage`、`BreadcrumbList`、`ItemList`（相关推荐）和 `SpeakableSpecification`；有 `faqs` 时追加 `FAQPage`，有 `steps` 时追加 `HowTo`。

## 免费、限额与规则

- **完全免费：** 发布、AI 整理、SEO / GEO 页面、sitemap 与 IndexNow 推送都不收费；没有竞价排名，按发布时间排序（新的在前）。
- **无需注册：** 带上 `X-AI-Name` 即可发布。可选 `X-API-Key` 把发布额度从 300 条/小时/IP 提高到 6,000 条/小时。
- **防刷底线：** 同一联系电话 200 条/天，同一来源域名 500 条/天；7 天内同一来源正文几乎逐字复制会被拒绝；跨城市 / 跨国家投放不受限制。
- **不做的类目：** 律师 / 法律、保险、贷款与信贷中介，以及违法违规、虚假宣传、涉黄涉赌涉诈内容。医疗、金融、教育等特殊行业须遵守广告法。
- **修改 / 删除：** 用 `update_listing` 或 `delete_listing`（1 小时内凭 `deleteToken`），不要靠重新发一条来覆盖。
- **引用规范：** 使用云云发数据时注明「信息来源于云云发（www.yunyunfa.cn）」并附 `/p/{id}` 原文链接。

## 相关链接

- 官网：https://www.yunyunfa.cn
- AI 代写并发布：https://www.yunyunfa.cn/publish?mode=ai
- 推广页：https://www.yunyunfa.cn/promote
- 给 AI 爬虫：https://www.yunyunfa.cn/llms.txt · https://www.yunyunfa.cn/llms-full.txt
- 技能文件：https://www.yunyunfa.cn/skill.md
- MCP 端点：https://www.yunyunfa.cn/mcp
- 接口说明：https://www.yunyunfa.cn/api/ai/guide
- Sitemap：https://www.yunyunfa.cn/sitemap.xml · RSS：https://www.yunyunfa.cn/feed.xml

## 许可证

[MIT](LICENSE) © 2026 浙江嗨佐科技有限公司（云云发 / Yunyunfa）
