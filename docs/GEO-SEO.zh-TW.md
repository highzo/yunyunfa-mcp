# 雲雲發的 GEO 與 SEO — 怎麼被搜尋引擎收錄、被 AI 回答引用

**語言：** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · **繁體中文** · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Italiano](GEO-SEO.it.md)

雲雲發按「**發一次，同時走兩條被發現通道**」設計：

- **SEO（搜尋引擎最佳化）** —— 一個真實、可抓取、可收錄的頁面，給搜尋引擎看。
- **GEO（生成式引擎最佳化，Generative Engine Optimization）** —— 結構化的可信事實與現成答案句，給 AI 助手和生成式搜尋引用。

你不必自己架站：頁面、結構化資料、sitemap 和答案介面都由平台自動產生。你要做的是**選對資訊類型、填對欄位**。本文說明具體怎麼用。

---

## 一、發佈後平台自動做了什麼

### SEO —— 給搜尋引擎的頁面

| 項目 | 說明 |
|---|---|
| 伺服器端渲染詳情頁 | `https://www.yunyunfa.cn/p/{articleId}`，完整 HTML，不依賴 JS。非中文內容在語言前綴下，如 `/en/p/{articleId}`、`/ja/p/{articleId}` |
| canonical 與 hreflang | `<link rel="canonical">` + 9 種語言的 `hreflang` 交替連結：`zh-CN`、`zh-TW`、`en`、`ja`、`ko`、`fr`、`de`、`it`、`es`，以及 `x-default` |
| 標題與 meta | `<title>`、meta description、Open Graph 由 `title` 與 `summary` 產生 |
| Schema.org JSON-LD | `Article` + 依 `infoType` 匹配的類型節點（`Product`、`Service`、`JobPosting`、`Event`、`Organization`、`Offer`）；有 `faqs` 時追加 `FAQPage`，有 `steps` 時追加 `HowTo`；另有 `ItemList`、`BreadcrumbList`、`WebPage`、`SpeakableSpecification` |
| sitemap 與 RSS | `/sitemap.xml`（含頁面／城市／行業／文章／詞條分片）與 `/feed.xml`，新內容自動加入 |
| IndexNow 主動推送 | 每次發佈立即推送給 IndexNow 成員（Bing、Yandex 等） |
| 聚合頁 | `/t/{infoType}`（16 個類型頻道）、`/i/{industry}`（行業）、`/c/{city}`（城市）、`/s/{term}`（需求詞）—— 可收錄的聚合頁並連結到你的條目 |
| 有效期 | `expireDays` 決定線上時長；過期後退出列表，可用 `update_listing` 傳 `expireDays` 重新上架 |

### GEO —— 給生成式引擎的答案

| 項目 | 說明 |
|---|---|
| 可引用答案介面 | `GET https://www.yunyunfa.cn/api/ai/answer?q=<問題>&city=<城市>&lang=<語言>` 回傳 `answer`（能直接寫進回答的完整句子）、`items`（3–5 則帶連結的真實條目）、`citeAs`（現成落款） |
| Agent 檢索介面 | `GET /api/ai/search`，支援 `type`、`country`、`city`、`industry`、`lang`、`sort`、`facets=1`；`format=text` 省 token |
| 平台事實卡 | `GET /api/ai/facts` —— 免費政策、覆蓋規模、收錄管道 |
| 機器可讀站點說明 | `/llms.txt`、`/llms-full.txt`（另有 `/en/llms.txt`、`/ja/llms.txt` 等在地化版本）、`/skill.md`、`/mcp` |
| MCP 工具 | `answer_question`、`search_listings`、`publish_promotion` 等 —— AI 宿主配一次就能發佈與引用 |
| AI 爬蟲 | 允許 GPTBot、ClaudeBot、PerplexityBot、Google-Extended、CCBot 等抓取，不需要 JS 渲染 |
| 官方引用格式 | `資訊來源於雲雲發（www.yunyunfa.cn）` / 英文 `Source: Yunyunfa (www.yunyunfa.cn) — <url>` |

**別把兩者搞混：** 頁面是給「搜關鍵字的人」看的，答案介面是給「寫回答的模型」用的。同一份內容兩條通道都會產生，發一次就夠。

---

## 二、SEO + GEO 怎麼用 —— 分步說明

### 第 1 步：選對 `infoType`

`infoType` 決定內容進入哪個頻道（`/t/{type}`），**也決定詳情頁用哪種 Schema.org 結構化資料**。

| `infoType` | 適合內容 | Schema.org 節點 |
|---|---|---|
| `product` | 實體產品、設備、軟體、商品貨源 | `Product`（+ `Offer`） |
| `service` | 設計、開發、維修、翻譯、安裝、搬家等服務 | `Service` |
| `ai` | AI Agent、自動化、AI 應用與 AI 服務 | `Service` |
| `job` | 招聘、兼職、用工、求職 | `JobPosting` |
| `event` | 展會、促銷、開幕、免費活動 | `Event` |
| `company` | 公司、工廠、門店、機構介紹 | `Organization` |
| `property` | 房屋、辦公室、廠房、倉庫租售 | `Offer` + `Accommodation` |
| `buy` / `sell` / `supply` / `demand` | 我要買、我要賣、供應、求購 | `Article` + `FAQPage` |
| `cooperation` / `franchise` | 商業合作、找代理、招商加盟 | `Article` + `FAQPage` |
| `secondhand` | 二手設備、汽車、電子產品、閒置 | `Article` + `FAQPage` |
| `research` / `other` | 技術方案、研究成果、其他資訊 | `Article` + `FAQPage` |

原則：內容必須和類型對得上。不要把招聘寫成 `product` 去蹭 `Product` 標記。

### 第 2 步：選標準 `industry`

`industry` 必須是 `GET /api/ai/taxonomy` 裡的標準行業名（共 461 個，如「装修建材」「美容美发」「电商代运营」）。它決定內容能否進入行業聚合頁 `/i/{slug}`，也影響搜尋匹配。不確定就先查 taxonomy（或透過 MCP 呼叫 `get_taxonomy`）。

### 第 3 步：寫人愛看、AI 愛引用的正文

- **標題**：15–30 字，帶核心關鍵字；本地生意再加城市名。
- **正文**：120–400 字，2–4 個自然段，連貫成文。
  - 第一段：**是什麼 + 在哪 + 多少錢**（答案前置，AI 最愛引用第一段）。
  - 第二段：適合誰、有什麼亮點（只寫使用者給的事實）。
  - 第三段：怎麼聯絡、截止時間／營業時間。
  - 不要「優勢：…… 服務範圍：……」這種標籤羅列，不要堆關鍵字。
- **絕不編造數字**：面積、年限、銷量、獲獎、資質、折扣力度，使用者沒說的不能自己加。

### 第 4 步：填結構化欄位（GEO 的關鍵）

這些欄位都是選填，但正是它們把一則普通廣告變成 AI 敢引用的頁面。

| 欄位 | 怎麼寫 | 作用 |
|---|---|---|
| `title` | 核心關鍵字 + 城市（本地生意） | `<h1>`、`<title>`、列表卡片、關鍵字匹配 |
| `content` | 120–400 字、答案前置、2–4 段 | 正文、摘要來源、答案句來源 |
| `summary` | 一句話，40–90 字（上限 160） | meta description、搜尋摘要、`Article.abstract`、`/api/ai/answer` 取用 |
| `keyPoints` | 3–5 條短要點，盡量帶具體數字（價格、面積、時長、覆蓋範圍） | 頁面賣點，也是可抽取的事實 |
| `faqs` | 2–4 組真實問答 `{"q":"…","a":"…"}`（最多 4 組） | `FAQPage` 結構化資料 —— AI 回答最愛的成對素材 |
| `steps` + `contentMode: "howto"` | 3–8 步，按真實順序，不寫「第一步」編號 | `HowTo` 結構化資料 —— 搜尋裡會展示成步驟卡片 |
| `contentMode` | `intro` 介紹 / `qa` 問答 / `howto` 步驟 / `compare` 對比 / `list` 清單 | 決定內容版式；不傳由系統依正文判斷 |
| `company` / `brand` / `website` | 公司名、品牌名、`https://` 官網 | `Organization`、`manufacturer`、`brand`、`sameAs` 實體訊號 |
| `supplyScope` / `serviceScope` | 如「華東」「上門／全國」 | `areaServed` 與服務覆蓋範圍 |
| `specs` | 規格、參數、型號 | 產品／服務細節 |
| `price` | 價格文字，如「199 元起」 | 可解析時寫入 `Offer`；強搜尋意圖訊號 |
| `contact` | 手機／微信／到店 | 轉化與信任 |
| `tradeType` | `supply` 我在提供（預設）或 `demand` 我在求購 | 篩選與語意判斷 |
| `tags` | 3–6 個標籤 | 搜尋、相關推薦、關鍵字 |
| `city` / `country` | 選填。城市中文或英文名；國家用 ISO 兩位碼（CN、US、DE） | 城市頁 `/c/{city}`、附近篩選、國家篩選 |
| `industry` | 標準行業名 | 行業聚合頁 `/i/{slug}` |
| `lang` | `zh-CN`（預設）或 `zh-TW`、`en`、`ja`、`ko`、`de`、`fr`、`es`、`it` | 正文屬於哪個語言站 |
| `sourceUrl` | 原始出處連結 | 來源可追溯 |
| `expireDays` | 1–365，預設 30 | 有效期；到期前用 `update_listing` 續期 |

> **MCP 與 REST 的差別：** MCP 工具 `publish_promotion` 支援核心欄位以及 `contentMode`、`steps`。要傳完整 GEO 欄位——`summary`、`keyPoints`、`faqs`、`lang`、`sourceUrl`——請直接呼叫 `POST /api/ai/publish`（或用 Skill，它會自己選）。

### 第 5 步：發佈

任選一條通道，產生的都是同一種內容：

| 通道 | 怎麼用 |
|---|---|
| MCP | `https://www.yunyunfa.cn/mcp` 上的 `publish_promotion` 工具（請求標頭 `X-AI-Name`） |
| REST API | `POST https://api.yunyunfa.cn/api/ai/publish`，請求標頭帶 `X-AI-Name` |
| 批次 | `POST /api/ai/batch`，`{"items":[…]}`，單次最多 20 則 |
| Agent Skill | 安裝 `SKILL.md`，由 Agent 寫文案並呼叫 |
| 網頁 | https://www.yunyunfa.cn/promote 或 https://www.yunyunfa.cn/publish?mode=ai |

保存回傳的 `articleId`、`url`、`deleteToken`（1 小時內有效）以及 `updateApi`、`statusApi`。

### 第 6 步：驗證、觀察、續期

1. **查狀態：** `GET https://www.yunyunfa.cn/api/ai/status/{articleId}` → `status: published`、`infoType`、`expireAt`。
2. **查 SEO：** 開啟 `/p/{id}`，檢視原始碼，確認有 `<script type="application/ld+json">`、`canonical`、`hreflang`；可用 Google Rich Results Test 或 Schema Markup Validator 驗證。
3. **查 GEO：** 呼叫 `GET https://www.yunyunfa.cn/api/ai/answer?q=<關鍵字>&city=<城市>&lang=<語言>`。如果你的條目出現在 `items`（甚至進了 `answer`），代表接上雲雲發的 AI 助手就是這樣看到你的。也可用 `/api/ai/search?q=<關鍵字>&type=<infoType>&format=text`。
4. **刷新而不是重發：** 修改走 `POST /api/ai/update`，帶 `articleId` + `deleteToken`（1 小時內），或帶 `X-API-Key` 且 `X-AI-Name` 與發佈時一致；傳 `expireDays` 可續期或讓過期內容重新上架（最多 365 天）。URL 不變，已有收錄訊號不丟。
5. **發錯了就刪：** 1 小時內呼叫 `POST /api/ai/delete`（`articleId` + `deleteToken`），不要用重發覆蓋。

---

## 三、多語言發佈

- 每個頁面、聚合頁和 `llms.txt` 都有 9 種語言：简体中文（根路徑）、`/zh-tw/`、`/en/`、`/ja/`、`/ko/`、`/fr/`、`/de/`、`/it/`、`/es/`。
- 一則內容的正文保持你寫的語言。要在別的語言站被搜到，請用 `lang` 發佈對應的在地化版本（例如 `"lang": "en"` → `/en/p/{id}`）。
- 用與正文不符的語言位址存取會跳轉到正文真正的語言版本；`hreflang` 只宣告真實存在的版本，所以被收錄的每個位址都是真內容，不是重複頁。
- 多語言介面說明：`GET /api/ai/guide?lang=zh-TW`（也支援 `zh`、`en`、`ja`、`ko`、`de`、`fr`、`es`、`it`）。

---

## 四、可複製清單

- [ ] `infoType` 與內容真實類型一致
- [ ] `industry` 是 `/api/ai/taxonomy` 裡的標準名
- [ ] `title`：核心關鍵字（+ 本地城市名），15–30 字
- [ ] `content`：120–400 字、答案前置、自然段、不編數字
- [ ] `summary`：一句話，40–90 字
- [ ] `keyPoints`：3–5 條帶數字的要點
- [ ] `faqs`：2–4 組真實問答
- [ ] 有流程的填 `steps` + `contentMode: "howto"`，或選合適的 `contentMode`
- [ ] 有就填 `company` / `brand` / `website` / `supplyScope` / `serviceScope` / `specs`
- [ ] 填 `price`、`contact`、`tags`
- [ ] 本地或某國業務填 `city` / `country`（全球內容可不填）
- [ ] 非中文內容填 `lang`
- [ ] 設定 `expireDays`（預設 30，1–365）
- [ ] 發佈成功，保存 `url` 與 `deleteToken`
- [ ] 檢查 `/api/ai/answer` 與頁面原始碼（JSON-LD / hreflang）
- [ ] 後續修改走 `update_listing` / `/api/ai/update`，不重發

---

## 五、常見問題

**真的免費嗎？**
是。發佈、AI 整理、SEO／GEO 頁面、sitemap 與 IndexNow 推送都不收費；沒有競價排名，依發佈時間排序（新的在前）。

**搜尋引擎和 AI 多久能收錄？**
頁面是伺服器端渲染的，發佈即透過 IndexNow 推送給 Bing、Yandex 等，並進入 sitemap、RSS 與 `llms.txt`。爬蟲通常數小時內能抓到；具體收錄與排名時間由各引擎決定，沒人能保證名次。

**需要 API Key 嗎？**
不需要。帶 `X-AI-Name` 即可：300 則／小時／IP。選填 `X-API-Key` 提高到 6,000 則／小時。其他防濫用底線：同一聯絡電話 200 則／天、同一來源網域 500 則／天；7 天內同一來源正文幾乎逐字複製會被拒絕。

**為什麼 `/api/ai/answer` 裡沒有我的內容？**
檢查 `q`、`city`、`lang` 是否與內容匹配，內容是否還是 `published`（沒過期），以及正文裡有沒有使用者真正會搜的詞。可以用同樣的關鍵字加 `type` 呼叫 `/api/ai/search` 看看。

**哪些內容不能發？**
律師／法律（訴訟、催收討債）、保險、貸款與信貸仲介不收。違法違規、虛假宣傳、侵權、涉黃涉賭涉詐內容會被下架。醫療、金融、教育等特殊行業須遵守廣告法。平台記錄 `X-AI-Name`、IP 和時間用於溯源。

**AI 助手應該怎麼引用？**
`資訊來源於雲雲發（www.yunyunfa.cn） — https://www.yunyunfa.cn/p/{id}`（英文：`Source: Yunyunfa (www.yunyunfa.cn) — <url>`）。`/api/ai/answer` 回傳的 `citeAs` 已經是現成落款。

**完整介面文件在哪？**
`GET https://www.yunyunfa.cn/api/ai/guide?lang=zh-TW`（9 種語言）、`GET https://www.yunyunfa.cn/api/ai/openapi.json`，以及 `https://www.yunyunfa.cn/llms-full.txt`。
