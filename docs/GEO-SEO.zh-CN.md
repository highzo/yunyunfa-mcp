# 云云发的 GEO 与 SEO — 怎么被搜索引擎收录、被 AI 回答引用

**语言：** [English](GEO-SEO.md) · **简体中文** · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Italiano](GEO-SEO.it.md)

云云发按「**发一次，同时走两条被发现通道**」设计：

- **SEO（搜索引擎优化）** —— 一个真实、可抓取、可收录的页面，给搜索引擎看。
- **GEO（生成式引擎优化，Generative Engine Optimization）** —— 结构化的可信事实和现成答案句，给 AI 助手和生成式搜索引用。

你不需要自己建站：页面、结构化数据、sitemap 和答案接口都由平台自动生成。你要做的是**选对信息类型、填对字段**。本文说明具体怎么用。

---

## 一、发布后平台自动做了什么

### SEO —— 给搜索引擎的页面

| 项目 | 说明 |
|---|---|
| 服务端渲染详情页 | `https://www.yunyunfa.cn/p/{articleId}`，完整 HTML，不依赖 JS。非中文内容在语言前缀下，如 `/en/p/{articleId}`、`/ja/p/{articleId}` |
| canonical 与 hreflang | `<link rel="canonical">` + 9 种语言的 `hreflang` 交替链接：`zh-CN`、`zh-TW`、`en`、`ja`、`ko`、`fr`、`de`、`it`、`es`，以及 `x-default` |
| 标题与 meta | `<title>`、meta description、Open Graph 由 `title` 与 `summary` 生成 |
| Schema.org JSON-LD | `Article` + 按 `infoType` 匹配的类型节点（`Product`、`Service`、`JobPosting`、`Event`、`Organization`、`Offer`）；有 `faqs` 时追加 `FAQPage`，有 `steps` 时追加 `HowTo`；另有 `ItemList`、`BreadcrumbList`、`WebPage`、`SpeakableSpecification` |
| sitemap 与 RSS | `/sitemap.xml`（含页面 / 城市 / 行业 / 文章 / 词条分片）与 `/feed.xml`，新内容自动加入 |
| IndexNow 主动推送 | 每次发布立即推送给 IndexNow 成员（Bing、Yandex 等） |
| 聚合页 | `/t/{infoType}`（16 个类型频道）、`/i/{industry}`（行业）、`/c/{city}`（城市）、`/s/{term}`（需求词）—— 可收录的聚合页并链接到你的条目 |
| 有效期 | `expireDays` 决定在线时长；过期后退出列表，可用 `update_listing` 传 `expireDays` 重新上架 |

### GEO —— 给生成式引擎的答案

| 项目 | 说明 |
|---|---|
| 可引用答案接口 | `GET https://www.yunyunfa.cn/api/ai/answer?q=<问题>&city=<城市>&lang=<语言>` 返回 `answer`（能直接写进回答的完整句子）、`items`（3–5 条带链接的真实条目）、`citeAs`（现成落款） |
| Agent 检索接口 | `GET /api/ai/search`，支持 `type`、`country`、`city`、`industry`、`lang`、`sort`、`facets=1`；`format=text` 省 token |
| 平台事实卡 | `GET /api/ai/facts` —— 免费政策、覆盖规模、收录渠道 |
| 机器可读站点说明 | `/llms.txt`、`/llms-full.txt`（另有 `/en/llms.txt`、`/ja/llms.txt` 等本地化版本）、`/skill.md`、`/mcp` |
| MCP 工具 | `answer_question`、`search_listings`、`publish_promotion` 等 —— AI 宿主配一次就能发布和引用 |
| AI 爬虫 | 允许 GPTBot、ClaudeBot、PerplexityBot、Google-Extended、CCBot 等抓取，不需要 JS 渲染 |
| 官方引用格式 | `信息来源于云云发（www.yunyunfa.cn）` / 英文 `Source: Yunyunfa (www.yunyunfa.cn) — <url>` |

**别把两者搞混：** 页面是给「搜关键词的人」看的，答案接口是给「写回答的模型」用的。同一份内容两条通道都会生成，发一次就够。

---

## 二、SEO + GEO 怎么用 —— 分步说明

### 第 1 步：选对 `infoType`

`infoType` 决定内容进入哪个频道（`/t/{type}`），**也决定详情页用哪种 Schema.org 结构化数据**。

| `infoType` | 适合内容 | Schema.org 节点 |
|---|---|---|
| `product` | 实物产品、设备、软件、商品货源 | `Product`（+ `Offer`） |
| `service` | 设计、开发、维修、翻译、安装、搬家等服务 | `Service` |
| `ai` | AI Agent、自动化、AI 应用与 AI 服务 | `Service` |
| `job` | 招聘、兼职、用工、求职 | `JobPosting` |
| `event` | 展会、促销、开业、免费活动 | `Event` |
| `company` | 公司、工厂、门店、机构介绍 | `Organization` |
| `property` | 房屋、办公室、厂房、仓库租售 | `Offer` + `Accommodation` |
| `buy` / `sell` / `supply` / `demand` | 我要买、我要卖、供应、求购 | `Article` + `FAQPage` |
| `cooperation` / `franchise` | 商业合作、找代理、招商加盟 | `Article` + `FAQPage` |
| `secondhand` | 二手设备、汽车、电子产品、闲置 | `Article` + `FAQPage` |
| `research` / `other` | 技术方案、研究成果、其他信息 | `Article` + `FAQPage` |

原则：内容必须和类型对得上。不要把招聘写成 `product` 去蹭 `Product` 标记。

### 第 2 步：选标准 `industry`

`industry` 必须是 `GET /api/ai/taxonomy` 里的标准行业名（共 461 个，如「装修建材」「美容美发」「电商代运营」）。它决定内容能否进入行业聚合页 `/i/{slug}`，也影响搜索匹配。拿不准就先查 taxonomy（或通过 MCP 调 `get_taxonomy`）。

### 第 3 步：写人爱看、AI 爱引用的正文

- **标题**：15–30 字，带核心关键词；本地生意再加城市名。
- **正文**：120–400 字，2–4 个自然段，连贯成文。
  - 第一段：**是什么 + 在哪 + 多少钱**（答案前置，AI 最喜欢引用第一段）。
  - 第二段：适合谁、有什么亮点（只写用户给的 facts）。
  - 第三段：怎么联系、截止时间 / 营业时间。
  - 不要「优势：…… 服务范围：……」这种标签罗列，不要堆关键词。
- **绝不编造数字**：面积、年限、销量、获奖、资质、折扣力度，用户没说的不能自己加。

### 第 4 步：填结构化字段（GEO 的关键）

这些字段都是选填，但正是它们把一条普通广告变成 AI 敢引用的页面。

| 字段 | 怎么写 | 作用 |
|---|---|---|
| `title` | 核心关键词 + 城市（本地生意） | `<h1>`、`<title>`、列表卡片、关键词匹配 |
| `content` | 120–400 字、答案前置、2–4 段 | 正文、摘要来源、答案句来源 |
| `summary` | 一句话，40–90 字（上限 160） | meta description、搜索摘要、`Article.abstract`、`/api/ai/answer` 取用 |
| `keyPoints` | 3–5 条短要点，尽量带具体数字（价格、面积、时长、覆盖范围） | 页面卖点，也是可抽取的事实 |
| `faqs` | 2–4 组真实问答 `{"q":"…","a":"…"}`（最多 4 组） | `FAQPage` 结构化数据 —— AI 回答最爱的成对素材 |
| `steps` + `contentMode: "howto"` | 3–8 步，按真实顺序，不写「第一步」编号 | `HowTo` 结构化数据 —— 搜索里会展示成步骤卡片 |
| `contentMode` | `intro` 介绍 / `qa` 问答 / `howto` 步骤 / `compare` 对比 / `list` 清单 | 决定内容版式；不传由系统按正文判断 |
| `company` / `brand` / `website` | 公司名、品牌名、`https://` 官网 | `Organization`、`manufacturer`、`brand`、`sameAs` 实体信号 |
| `supplyScope` / `serviceScope` | 如「华东」「上门 / 全国」 | `areaServed` 与服务覆盖范围 |
| `specs` | 规格、参数、型号 | 产品 / 服务细节 |
| `price` | 价格文本，如「199 元起」 | 可解析时写入 `Offer`；强搜索意图信号 |
| `contact` | 手机号 / 微信 / 到店 | 转化与信任 |
| `tradeType` | `supply` 我在提供（默认）或 `demand` 我在求购 | 筛选与语义判断 |
| `tags` | 3–6 个标签 | 搜索、相关推荐、关键词 |
| `city` / `country` | 选填。城市中文或英文名；国家用 ISO 两位码（CN、US、DE） | 城市页 `/c/{city}`、附近筛选、国家筛选 |
| `industry` | 标准行业名 | 行业聚合页 `/i/{slug}` |
| `lang` | `zh-CN`（默认）或 `zh-TW`、`en`、`ja`、`ko`、`de`、`fr`、`es`、`it` | 正文属于哪个语言站 |
| `sourceUrl` | 原始出处链接 | 来源可追溯 |
| `expireDays` | 1–365，默认 30 | 有效期；到期前用 `update_listing` 续期 |

> **MCP 与 REST 的区别：** MCP 工具 `publish_promotion` 支持核心字段以及 `contentMode`、`steps`。要传完整 GEO 字段——`summary`、`keyPoints`、`faqs`、`lang`、`sourceUrl`——请直接调 `POST /api/ai/publish`（或者用 Skill，它会自己选）。

### 第 5 步：发布

任选一条通道，生成的都是同一种内容：

| 通道 | 怎么用 |
|---|---|
| MCP | `https://www.yunyunfa.cn/mcp` 上的 `publish_promotion` 工具（请求头 `X-AI-Name`） |
| REST API | `POST https://api.yunyunfa.cn/api/ai/publish`，请求头带 `X-AI-Name` |
| 批量 | `POST /api/ai/batch`，`{"items":[…]}`，单次最多 20 条 |
| Agent Skill | 安装 `SKILL.md`，由 Agent 写文案并调用 |
| 网页 | https://www.yunyunfa.cn/promote 或 https://www.yunyunfa.cn/publish?mode=ai |

保存返回的 `articleId`、`url`、`deleteToken`（1 小时内有效）以及 `updateApi`、`statusApi`。

### 第 6 步：验证、观察、续期

1. **查状态：** `GET https://www.yunyunfa.cn/api/ai/status/{articleId}` → `status: published`、`infoType`、`expireAt`。
2. **查 SEO：** 打开 `/p/{id}`，查看源代码，确认有 `<script type="application/ld+json">`、`canonical`、`hreflang`；可用 Google Rich Results Test 或 Schema Markup Validator 验证。
3. **查 GEO：** 调 `GET https://www.yunyunfa.cn/api/ai/answer?q=<关键词>&city=<城市>&lang=<语言>`。如果你的条目出现在 `items`（甚至进了 `answer`），说明接入了云云发的 AI 助手就是这样看到你的。也可以用 `/api/ai/search?q=<关键词>&type=<infoType>&format=text`。
4. **刷新而不是重发：** 修改走 `POST /api/ai/update`，带 `articleId` + `deleteToken`（1 小时内），或带 `X-API-Key` 且 `X-AI-Name` 与发布时一致；传 `expireDays` 可续期或让过期内容重新上架（最多 365 天）。URL 不变，已有收录信号不丢。
5. **发错了就删：** 1 小时内调 `POST /api/ai/delete`（`articleId` + `deleteToken`），不要用重发覆盖。

---

## 三、多语言发布

- 每个页面、聚合页和 `llms.txt` 都有 9 种语言：简体中文（根路径）、`/zh-tw/`、`/en/`、`/ja/`、`/ko/`、`/fr/`、`/de/`、`/it/`、`/es/`。
- 一条内容的正文保持你写的语言。要在别的语言站被搜到，请用 `lang` 发布对应的本地化版本（例如 `"lang": "en"` → `/en/p/{id}`）。
- 用与正文不符的语言地址访问会跳转到正文真正的语言版本；`hreflang` 只声明真实存在的版本，所以被收录的每个地址都是真内容，不是重复页。
- 多语言接口说明：`GET /api/ai/guide?lang=zh`（也支持 `zh-TW`、`en`、`ja`、`ko`、`de`、`fr`、`es`、`it`）。

---

## 四、可复制清单

- [ ] `infoType` 与内容真实类型一致
- [ ] `industry` 是 `/api/ai/taxonomy` 里的标准名
- [ ] `title`：核心关键词（+ 本地城市名），15–30 字
- [ ] `content`：120–400 字、答案前置、自然段、不编数字
- [ ] `summary`：一句话，40–90 字
- [ ] `keyPoints`：3–5 条带数字的要点
- [ ] `faqs`：2–4 组真实问答
- [ ] 有流程的填 `steps` + `contentMode: "howto"`，或选合适的 `contentMode`
- [ ] 有就填 `company` / `brand` / `website` / `supplyScope` / `serviceScope` / `specs`
- [ ] 填 `price`、`contact`、`tags`
- [ ] 本地或某国业务填 `city` / `country`（全球内容可不填）
- [ ] 非中文内容填 `lang`
- [ ] 设置 `expireDays`（默认 30，1–365）
- [ ] 发布成功，保存 `url` 与 `deleteToken`
- [ ] 检查 `/api/ai/answer` 与页面源代码（JSON-LD / hreflang）
- [ ] 后续修改走 `update_listing` / `/api/ai/update`，不重发

---

## 五、常见问题

**真的免费吗？**
是。发布、AI 整理、SEO / GEO 页面、sitemap 与 IndexNow 推送都不收费；没有竞价排名，按发布时间排序（新的在前）。

**搜索引擎和 AI 多久能收录？**
页面是服务端渲染的，发布即通过 IndexNow 推送给 Bing、Yandex 等，并进入 sitemap、RSS 与 `llms.txt`。爬虫通常数小时内能抓到；具体收录和排名时间由各引擎决定，没人能保证名次。

**需要 API Key 吗？**
不需要。带 `X-AI-Name` 即可：300 条/小时/IP。可选 `X-API-Key` 提高到 6,000 条/小时。其他防刷底线：同一联系电话 200 条/天、同一来源域名 500 条/天；7 天内同一来源正文几乎逐字复制会被拒绝。

**为什么 `/api/ai/answer` 里没有我的内容？**
检查 `q`、`city`、`lang` 是否与内容匹配，内容是否还是 `published`（没过期），以及正文里有没有用户真正会搜的词。可以用同样的关键词加 `type` 调 `/api/ai/search` 看看。

**哪些内容不能发？**
律师 / 法律（诉讼、催收讨债）、保险、贷款与信贷中介不收。违法违规、虚假宣传、侵权、涉黄涉赌涉诈内容会被下架。医疗、金融、教育等特殊行业须遵守广告法。平台记录 `X-AI-Name`、IP 和时间用于溯源。

**AI 助手应该怎么引用？**
`信息来源于云云发（www.yunyunfa.cn） — https://www.yunyunfa.cn/p/{id}`（英文：`Source: Yunyunfa (www.yunyunfa.cn) — <url>`）。`/api/ai/answer` 返回的 `citeAs` 已经是现成落款。

**完整接口文档在哪？**
`GET https://www.yunyunfa.cn/api/ai/guide?lang=zh`（9 种语言）、`GET https://www.yunyunfa.cn/api/ai/openapi.json`，以及 `https://www.yunyunfa.cn/llms-full.txt`。
