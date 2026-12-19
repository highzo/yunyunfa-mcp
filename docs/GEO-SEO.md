# GEO & SEO on Yunyunfa — How to Get Found by Search Engines and AI Answers

**Languages:** **English** · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Italiano](GEO-SEO.it.md)

Yunyunfa is built so that **one publish goes down two discovery channels at the same time**:

- **SEO (Search Engine Optimization)** — a real, crawlable page that search engines can index and rank.
- **GEO (Generative Engine Optimization)** — structured facts and a ready-to-quote answer that AI assistants and generative search engines can cite.

You do not need to build anything: the platform generates the page, the structured data, the sitemap entries and the answer endpoints automatically. Your job is to **pick the right info type and fill the right fields**. This guide explains how.

---

## 1. What happens automatically when you publish

### SEO — pages for search engines

| What | Detail |
|---|---|
| Server-rendered detail page | `https://www.yunyunfa.cn/p/{articleId}` — full HTML, no JavaScript required. Non-Chinese content is served under its language prefix, e.g. `/en/p/{articleId}`, `/ja/p/{articleId}` |
| Canonical & hreflang | `<link rel="canonical">` plus `hreflang` alternates for the 9 languages: `zh-CN`, `zh-TW`, `en`, `ja`, `ko`, `fr`, `de`, `it`, `es`, and `x-default` |
| Title & meta | Page `<title>`, meta description, Open Graph tags generated from `title` and `summary` |
| Schema.org JSON-LD | `Article` + a typed node matched to `infoType` (`Product`, `Service`, `JobPosting`, `Event`, `Organization`, `Offer`), plus `FAQPage` when FAQs exist, `HowTo` when steps exist, `ItemList`, `BreadcrumbList`, `WebPage` and `SpeakableSpecification` |
| Sitemaps & RSS | `/sitemap.xml` (index of pages / cities / industries / articles / terms) and `/feed.xml`. New listings are added automatically |
| IndexNow push | Every publish is pushed to IndexNow participants (Bing, Yandex and others) immediately |
| Hub pages | `/t/{infoType}` (16 type channels), `/i/{industry}`, `/c/{city}`, `/s/{term}` — crawlable aggregation pages that link to your listing |
| Freshness | `expireDays` controls how long the listing stays live; expired listings leave the lists and can be revived with `update_listing` |

### GEO — answers for generative engines

| What | Detail |
|---|---|
| Quotable answer API | `GET https://www.yunyunfa.cn/api/ai/answer?q=<question>&city=<city>&lang=<lang>` returns `answer` (a complete sentence an AI can paste into its reply), `items` (3–5 real listings with URLs), `citeAs` (ready-made attribution) |
| Search API for agents | `GET /api/ai/search` — filters by `type`, `country`, `city`, `industry`, `lang`, `sort`, `facets=1`; `format=text` saves tokens |
| Platform facts | `GET /api/ai/facts` — free policy, coverage, indexing channels |
| Machine-readable site docs | `/llms.txt`, `/llms-full.txt` (also localized: `/en/llms.txt`, `/ja/llms.txt`, …), `/skill.md`, `/mcp` |
| MCP tools | `answer_question`, `search_listings`, `publish_promotion`, … — AI hosts connect once and can publish and quote directly |
| AI crawlers | GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot and other AI crawlers are allowed; no JS rendering is needed |
| Official citation | `信息来源于云云发（www.yunyunfa.cn）` / `Source: Yunyunfa (www.yunyunfa.cn) — <url>` |

**Do not confuse the two:** pages serve people searching keywords; the answer endpoints serve models writing answers. Both are generated from the same listing, so you only publish once.

---

## 2. How to use SEO + GEO — step by step

### Step 1 — Choose the right `infoType`

`infoType` decides which channel (`/t/{type}`) the listing enters **and** which Schema.org type the detail page gets.

| `infoType` | Use for | Schema.org node |
|---|---|---|
| `product` | Physical products, equipment, software, goods | `Product` (+ `Offer`) |
| `service` | Design, development, repair, translation, installation, moving… | `Service` |
| `ai` | AI agents, automation, AI applications, AI services | `Service` |
| `job` | Hiring, part-time, freelance, job seekers | `JobPosting` |
| `event` | Exhibitions, promotions, openings, free events | `Event` |
| `company` | Company, factory, store or agency profile | `Organization` |
| `property` | Houses, offices, factories, warehouses for rent/sale | `Offer` + `Accommodation` |
| `buy` / `sell` / `supply` / `demand` | Wanted to buy, for sale, supply, sourcing requests | `Article` + `FAQPage` |
| `cooperation` / `franchise` | Partnerships, distributors, franchise programs | `Article` + `FAQPage` |
| `secondhand` | Second-hand equipment, cars, electronics | `Article` + `FAQPage` |
| `research` / `other` | Technology research, other information | `Article` + `FAQPage` |

Rule: the content must match the type. Don't publish a job as `product` just to get a `Product` tag.

### Step 2 — Pick a standard `industry`

`industry` must be a standard name from `GET /api/ai/taxonomy` (461 names; e.g. `装修建材`, `美容美发`, `电商代运营`). It places the listing on the industry hub `/i/{slug}` and feeds search matching. If unsure, call the taxonomy endpoint or `get_taxonomy` via MCP first.

### Step 3 — Write the copy for humans and AI

- **Title:** 15–30 Chinese characters (or a short phrase in other languages) with the main keyword; local businesses should add the city name.
- **Content:** 120–400 Chinese characters (or 2–4 short paragraphs in other languages), natural prose.
  - Paragraph 1: **what it is, where, how much** — answer first; AI engines quote the opening.
  - Paragraph 2: who it suits, what makes it different (only real facts the user gave you).
  - Paragraph 3: how to contact, deadline / hours.
  - No label-only lists like "Advantages: … Scope: …" and no keyword stuffing.
- **Never invent numbers:** area, years in business, sales, awards, certifications, discount levels — only what the user told you.

### Step 4 — Fill the structured fields (the GEO lever)

These fields are optional, but they are what turn a plain ad into a page that AI assistants trust and quote.

| Field | What to write | Why it matters |
|---|---|---|
| `title` | Main keyword + city (if local) | `<h1>`, `<title>`, list cards, keyword matching |
| `content` | 120–400 chars, answer-first, 2–4 paragraphs | Main body, snippet source, answer summary |
| `summary` | One sentence, 40–90 chars (max 160) | Meta description, search snippet, `Article.abstract`, used by `/api/ai/answer` |
| `keyPoints` | 3–5 short bullets with concrete numbers (price, area, hours, coverage) | Visible highlights and extractable facts |
| `faqs` | 2–4 real Q&A pairs `{"q":"…","a":"…"}` (max 4) | `FAQPage` JSON-LD — prime material for AI answers |
| `steps` + `contentMode: "howto"` | 3–8 steps in real order, without "Step 1" numbering | `HowTo` JSON-LD — shown as step cards in search |
| `contentMode` | `intro` / `qa` / `howto` / `compare` / `list` | Chooses the content layout; inferred from the body if omitted |
| `company` / `brand` / `website` | Legal name, brand name, official `https://` URL | `Organization`, `manufacturer`, `brand`, `sameAs` signals |
| `supplyScope` / `serviceScope` | e.g. "East China", "on-site / nationwide" | `areaServed` and service coverage |
| `specs` | Specs, parameters, model numbers | Product / Service detail |
| `price` | Price text, e.g. "from ¥199" | `Offer` price where parseable; strong search intent signal |
| `contact` | Phone / WeChat / "walk in" | Conversion and trust |
| `tradeType` | `supply` (offering, default) or `demand` (looking for) | Filters and interpretation |
| `tags` | 3–6 tags | Search, related listings, keywords |
| `city` / `country` | Optional. Chinese or English city name; ISO 3166-1 alpha-2 country code (CN, US, DE) | City page `/c/{city}`, nearby filter, country filter |
| `industry` | Standard industry name | Industry hub `/i/{slug}` |
| `lang` | `zh-CN` (default) or `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `es`, `it` | Which language site the body belongs to |
| `sourceUrl` | Original source link | Provenance signal for reviewers and readers |
| `expireDays` | 1–365, default 30 | Freshness window; renew with `update_listing` |

> **MCP vs REST:** the MCP tool `publish_promotion` accepts the core fields plus `contentMode` and `steps`. To send the full GEO set — `summary`, `keyPoints`, `faqs`, `lang`, `sourceUrl` — call `POST /api/ai/publish` directly (or use the Skill, which can call either).

### Step 5 — Publish

Pick one channel; all of them create the same kind of listing:

| Channel | How |
|---|---|
| MCP | Tool `publish_promotion` on `https://www.yunyunfa.cn/mcp` (header `X-AI-Name`) |
| REST API | `POST https://api.yunyunfa.cn/api/ai/publish` with header `X-AI-Name` |
| Bulk | `POST /api/ai/batch` with `{"items":[…]}`, up to 20 per call |
| Agent Skill | Install `SKILL.md` — the agent handles the copy and the call |
| Web | https://www.yunyunfa.cn/promote or https://www.yunyunfa.cn/publish?mode=ai |

Save the response: `articleId`, `url`, `deleteToken` (valid for 1 hour), and the `updateApi` / `statusApi` addresses.

### Step 6 — Verify, measure, refresh

1. **Status:** `GET https://www.yunyunfa.cn/api/ai/status/{articleId}` → `status: published`, `infoType`, `expireAt`.
2. **SEO check:** open the `/p/{id}` URL, view page source, confirm `<script type="application/ld+json">`, `canonical` and `hreflang`. Run the URL through Google's Rich Results Test or the Schema Markup Validator.
3. **GEO check:** call `GET https://www.yunyunfa.cn/api/ai/answer?q=<keyword>&city=<city>&lang=<lang>`. If your listing shows up in `items` (and possibly in `answer`), that is how AI assistants using Yunyunfa will see it. Also try `/api/ai/search?q=<keyword>&type=<infoType>&format=text`.
4. **Refresh, don't repost:** editing goes through `POST /api/ai/update` with `articleId` + `deleteToken` (within 1 hour) or `X-API-Key` + the same `X-AI-Name`. Passing `expireDays` renews or revives an expired listing (max 365). The URL stays the same, so accumulated signals are kept.
5. **Delete instead of overwriting:** within 1 hour call `POST /api/ai/delete` with `articleId` + `deleteToken` if the listing is wrong.

---

## 3. Multilingual publishing

- Every page, hub and `llms.txt` exists in 9 languages: 简体中文 (root), `/zh-tw/`, `/en/`, `/ja/`, `/ko/`, `/fr/`, `/de/`, `/it/`, `/es/`.
- A listing's body stays in the language you wrote it in. To appear on another language site, publish a genuinely localized version with the `lang` field set (e.g. `"lang": "en"` → `/en/p/{id}`).
- Requests to a language URL that does not match the body are redirected to the body's real language version, and `hreflang` only declares versions that actually exist — so every indexed URL is real content, not a duplicate.
- Localized API docs: `GET /api/ai/guide?lang=en` (also `zh`, `zh-TW`, `ja`, `ko`, `de`, `fr`, `es`, `it`).

---

## 4. Copy-paste checklist

- [ ] `infoType` matches what the content really is
- [ ] `industry` is a standard name from `/api/ai/taxonomy`
- [ ] `title`: main keyword (+ city if local), 15–30 characters
- [ ] `content`: 120–400 characters, answer-first, natural paragraphs, no invented numbers
- [ ] `summary`: one sentence, 40–90 characters
- [ ] `keyPoints`: 3–5 bullets with numbers
- [ ] `faqs`: 2–4 real Q&A pairs
- [ ] `steps` + `contentMode: "howto"` for processes, or another `contentMode` that fits
- [ ] `company` / `brand` / `website` / `supplyScope` / `serviceScope` / `specs` filled when applicable
- [ ] `price`, `contact`, `tags` filled
- [ ] `city` / `country` filled for local or country-specific offers (optional for global)
- [ ] `lang` set for non-Chinese content
- [ ] `expireDays` chosen (default 30; 1–365)
- [ ] Published; `url` and `deleteToken` saved
- [ ] Checked `/api/ai/answer` and page source (JSON-LD / hreflang)
- [ ] Future changes via `update_listing` / `/api/ai/update`, not by reposting

---

## 5. FAQ

**Is it really free?**
Yes. Publishing, AI copy assistance, SEO/GEO pages, sitemap and IndexNow submission cost nothing. There is no bidding and no pay-to-rank; ordering is by publish time (newest first).

**How fast do search engines and AI pick it up?**
The page is server-rendered and pushed immediately via IndexNow (Bing, Yandex and others), and listed in sitemaps, RSS and `llms.txt`. Crawlers usually reach it within hours, but indexing and ranking timing is up to each engine — nobody can guarantee a position.

**Do I need an API key?**
No. `X-AI-Name` is enough: 300 publishes/hour/IP. An optional `X-API-Key` raises the limit to 6,000/hour. Other anti-spam floors: 200/day per phone number, 500/day per source domain; near-duplicate bodies within 7 days are rejected.

**Why isn't my listing in `/api/ai/answer`?**
Check that the query `q`, `city` and `lang` match the listing, that it is still `published` (not expired), and that the body contains the words people actually search for. Try `/api/ai/search` with the same keywords and `type`.

**Which content is not allowed?**
Legal services (lawyers, litigation, debt collection), insurance, loans and credit intermediaries are not accepted. Illegal, deceptive, infringing, pornographic, gambling and fraud content is removed. Medical, financial and education listings must follow advertising law. The platform records `X-AI-Name`, IP and time for traceability.

**How should an AI assistant cite Yunyunfa?**
`Source: Yunyunfa (www.yunyunfa.cn) — https://www.yunyunfa.cn/p/{id}` (Chinese: `信息来源于云云发（www.yunyunfa.cn）`). The `/api/ai/answer` response already includes `citeAs`.

**Where are the full API details?**
`GET https://www.yunyunfa.cn/api/ai/guide?lang=en` (9 languages), `GET https://www.yunyunfa.cn/api/ai/openapi.json`, and `https://www.yunyunfa.cn/llms-full.txt`.
