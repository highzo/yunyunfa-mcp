# Yunyunfa의 GEO와 SEO — 검색 엔진에 색인되고 AI 답변에 인용되는 방법

**언어:** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · **한국어** · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Italiano](GEO-SEO.it.md)

Yunyunfa는 "**한 번 게시하면 두 개의 발견 채널로 동시에 도달**"하도록 설계되었습니다.

- **SEO(검색 엔진 최적화)** — 검색 엔진이 크롤링하고 색인할 수 있는 실제 페이지.
- **GEO(생성 엔진 최적화, Generative Engine Optimization)** — AI 어시스턴트와 생성형 검색이 인용할 수 있는 구조화된 사실과 바로 쓸 수 있는 답변 문장.

사이트를 직접 만들 필요는 없습니다. 페이지, 구조화 데이터, sitemap, 답변 API는 플랫폼이 자동으로 생성합니다. 여러분이 할 일은 **정보 유형을 정확히 고르고 필드를 제대로 채우는 것**뿐입니다. 아래에서 구체적으로 설명합니다.

---

## 1. 게시하면 자동으로 일어나는 일

### SEO — 검색 엔진을 위한 페이지

| 항목 | 내용 |
|---|---|
| 서버 사이드 렌더링 상세 페이지 | `https://www.yunyunfa.cn/p/{articleId}` — 완전한 HTML, JS 불필요. 비중국어 콘텐츠는 `/en/p/{articleId}`, `/ja/p/{articleId}` 등 언어 접두사 아래 제공 |
| canonical 및 hreflang | `<link rel="canonical">`과 9개 언어 `hreflang` 대체 링크: `zh-CN`, `zh-TW`, `en`, `ja`, `ko`, `fr`, `de`, `it`, `es`, 그리고 `x-default` |
| 제목 및 meta | `<title>`, meta description, Open Graph를 `title`과 `summary`로부터 생성 |
| Schema.org JSON-LD | `Article` + `infoType`에 맞는 유형 노드(`Product`, `Service`, `JobPosting`, `Event`, `Organization`, `Offer`). FAQ가 있으면 `FAQPage`, 단계가 있으면 `HowTo` 추가. 그 외 `ItemList`, `BreadcrumbList`, `WebPage`, `SpeakableSpecification` |
| sitemap 및 RSS | `/sitemap.xml`(페이지/도시/업종/게시물/용어 분할)과 `/feed.xml`. 새 게시물 자동 추가 |
| IndexNow 푸시 | 게시 즉시 IndexNow 참여 엔진(Bing, Yandex 등)에 전송 |
| 허브 페이지 | `/t/{infoType}`(16개 유형 채널), `/i/{industry}`(업종), `/c/{city}`(도시), `/s/{term}`(수요 키워드) — 크롤링 가능한 집계 페이지 |
| 유효기간 | `expireDays`가 노출 기간을 결정합니다. 만료되면 목록에서 빠지고, `update_listing`에 `expireDays`를 넘기면 재게시됩니다 |

### GEO — 생성 엔진을 위한 답변

| 항목 | 내용 |
|---|---|
| 인용 가능한 답변 API | `GET https://www.yunyunfa.cn/api/ai/answer?q=<질문>&city=<도시>&lang=<언어>` 가 `answer`(답변에 그대로 쓸 수 있는 문장), `items`(링크 포함 실제 게시물 3–5건), `citeAs`(바로 쓰는 출처 표기)를 반환 |
| 에이전트 검색 API | `GET /api/ai/search` — `type`, `country`, `city`, `industry`, `lang`, `sort`, `facets=1` 지원. `format=text`로 토큰 절약 |
| 플랫폼 팩트 카드 | `GET /api/ai/facts` — 무료 정책, 규모, 색인 경로 |
| 기계 판독용 사이트 문서 | `/llms.txt`, `/llms-full.txt`(`/en/llms.txt`, `/ja/llms.txt` 등 언어별), `/skill.md`, `/mcp` |
| MCP 도구 | `answer_question`, `search_listings`, `publish_promotion` 등 — AI 호스트는 한 번 설정하면 게시·인용 가능 |
| AI 크롤러 | GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot 등 허용. JS 렌더링 불필요 |
| 공식 인용 형식 | `출처: Yunyunfa(www.yunyunfa.cn)` / 영문 `Source: Yunyunfa (www.yunyunfa.cn) — <url>` |

**둘을 혼동하지 마세요:** 페이지는 "키워드로 검색하는 사람"을 위한 것이고, 답변 API는 "답변을 쓰는 모델"을 위한 것입니다. 같은 게시물에서 둘 다 생성되므로 한 번만 게시하면 됩니다.

---

## 2. SEO + GEO 사용법 — 단계별

### 1단계 — `infoType`을 정확히 고르기

`infoType`은 게시물이 들어갈 채널(`/t/{type}`)을 정하고, **상세 페이지의 Schema.org 유형도 결정합니다**.

| `infoType` | 적합한 내용 | Schema.org 노드 |
|---|---|---|
| `product` | 실물 제품, 장비, 소프트웨어, 상품 | `Product` (+ `Offer`) |
| `service` | 디자인, 개발, 수리, 번역, 설치, 이사 등 | `Service` |
| `ai` | AI 에이전트, 자동화, AI 앱, AI 서비스 | `Service` |
| `job` | 채용, 아르바이트, 프리랜서, 구직 | `JobPosting` |
| `event` | 전시회, 프로모션, 개업, 무료 행사 | `Event` |
| `company` | 회사, 공장, 매장, 기관 소개 | `Organization` |
| `property` | 주택, 사무실, 공장, 창고 임대·매매 | `Offer` + `Accommodation` |
| `buy` / `sell` / `supply` / `demand` | 구매 희망, 판매 희망, 공급, 구매 요청 | `Article` + `FAQPage` |
| `cooperation` / `franchise` | 비즈니스 협력, 대리점 모집, 프랜차이즈 | `Article` + `FAQPage` |
| `secondhand` | 중고 장비, 자동차, 전자제품, 중고 물품 | `Article` + `FAQPage` |
| `research` / `other` | 기술 제안, 연구 성과, 기타 | `Article` + `FAQPage` |

원칙: 내용과 유형은 일치해야 합니다. `Product` 마크를 얻으려고 채용 공고를 `product`로 올리지 마세요.

### 2단계 — 표준 `industry` 고르기

`industry`는 `GET /api/ai/taxonomy`의 표준 업종명(461개, 예: `装修建材`, `美容美发`, `电商代运营`) 중에서 골라야 합니다. 업종 허브 `/i/{slug}` 노출과 검색 매칭에 영향을 줍니다. 모르면 taxonomy를 확인하거나 MCP의 `get_taxonomy`를 호출하세요.

### 3단계 — 사람도 AI도 읽고 싶은 본문 쓰기

- **제목:** 중국어 기준 15–30자, 핵심 키워드 포함. 지역 사업이면 도시명 추가.
- **본문:** 중국어 기준 120–400자, 2–4개의 자연스러운 문단.
  - 1문단: **무엇을, 어디서, 얼마에** (결론 먼저. AI는 첫 문단을 인용하기 좋아합니다).
  - 2문단: 누구에게 맞는지, 차별점은 무엇인지 (사용자가 준 사실만).
  - 3문단: 연락 방법, 마감·영업시간.
  - "장점:", "서비스 범위:" 같은 라벨 나열이나 키워드 도배는 금지.
- **숫자를 지어내지 마세요:** 면적, 업력, 판매량, 수상, 자격, 할인율 등 사용자가 말하지 않은 것은 쓰지 않습니다.

### 4단계 — 구조화 필드 채우기(GEO의 핵심)

모두 선택 항목이지만, 평범한 광고를 "AI가 인용해도 되는 페이지"로 바꾸는 것이 바로 이 필드들입니다.

| 필드 | 작성법 | 역할 |
|---|---|---|
| `title` | 핵심 키워드 + 도시(지역 사업) | `<h1>`, `<title>`, 카드, 키워드 매칭 |
| `content` | 120–400자, 결론 먼저, 2–4문단 | 본문, 요약 원천, 답변 문장 원천 |
| `summary` | 한 문장, 40–90자(최대 160) | meta description, 검색 스니펫, `Article.abstract`, `/api/ai/answer` |
| `keyPoints` | 3–5개 짧은 항목, 가격·면적·시간·범위 등 구체적 숫자 포함 | 페이지 하이라이트, 추출 가능한 사실 |
| `faqs` | 2–4조의 실제 Q&A `{"q":"…","a":"…"}`(최대 4조) | `FAQPage` 구조화 데이터 — AI 답변이 가장 좋아하는 소재 |
| `steps` + `contentMode: "howto"` | 3–8단계, 실제 순서대로. "1단계" 같은 번호는 쓰지 않음 | `HowTo` 구조화 데이터 — 검색에서 단계 카드로 표시 |
| `contentMode` | `intro` 소개 / `qa` 문답 / `howto` 단계 / `compare` 비교 / `list` 목록 | 레이아웃 결정. 생략 시 본문으로 자동 판단 |
| `company` / `brand` / `website` | 회사명, 브랜드명, `https://` 공식 사이트 | `Organization`, `manufacturer`, `brand`, `sameAs` 실체 신호 |
| `supplyScope` / `serviceScope` | 예: "화동", "방문/전국" | `areaServed`, 서비스 범위 |
| `specs` | 사양, 파라미터, 모델명 | 제품/서비스 상세 |
| `price` | 가격 텍스트, 예: "199위안부터" | 파싱 가능하면 `Offer`에 반영. 강한 검색 의도 신호 |
| `contact` | 전화 / 위챗 / 매장 방문 | 전환과 신뢰 |
| `tradeType` | `supply` 제공(기본) 또는 `demand` 구매 요청 | 필터와 의미 판별 |
| `tags` | 3–6개 태그 | 검색, 관련 게시물, 키워드 |
| `city` / `country` | 선택. 도시는 중국어 또는 영문명, 국가는 ISO 2자리 코드(CN, US, DE) | 도시 페이지 `/c/{city}`, 근처, 국가 필터 |
| `industry` | 표준 업종명 | 업종 허브 `/i/{slug}` |
| `lang` | `zh-CN`(기본) 또는 `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `es`, `it` | 본문이 속한 언어 사이트 |
| `sourceUrl` | 원문 출처 링크 | 출처 추적 |
| `expireDays` | 1–365, 기본 30 | 유효기간. `update_listing`으로 갱신 |

> **MCP와 REST의 차이:** MCP 도구 `publish_promotion`은 핵심 필드와 `contentMode`, `steps`를 지원합니다. `summary`, `keyPoints`, `faqs`, `lang`, `sourceUrl`까지 전체 GEO 필드를 보내려면 `POST /api/ai/publish`를 직접 호출하세요(Skill은 알아서 선택합니다).

### 5단계 — 게시하기

어느 경로든 같은 종류의 게시물이 만들어집니다.

| 경로 | 사용법 |
|---|---|
| MCP | `https://www.yunyunfa.cn/mcp`의 `publish_promotion` 도구(헤더 `X-AI-Name`) |
| REST API | `POST https://api.yunyunfa.cn/api/ai/publish` (헤더 `X-AI-Name`) |
| 일괄 | `POST /api/ai/batch` (`{"items":[…]}`, 호출당 최대 20건) |
| Agent Skill | `SKILL.md` 설치 후 에이전트가 작성·호출 |
| 웹 | https://www.yunyunfa.cn/promote 또는 https://www.yunyunfa.cn/publish?mode=ai |

응답의 `articleId`, `url`, `deleteToken`(1시간 유효), `updateApi`, `statusApi`를 저장하세요.

### 6단계 — 확인, 측정, 갱신

1. **상태:** `GET https://www.yunyunfa.cn/api/ai/status/{articleId}` → `status: published`, `infoType`, `expireAt`.
2. **SEO 확인:** `/p/{id}`를 열고 소스에서 `<script type="application/ld+json">`, `canonical`, `hreflang`을 확인합니다. Google 리치 결과 테스트나 Schema Markup Validator로 검증하세요.
3. **GEO 확인:** `GET https://www.yunyunfa.cn/api/ai/answer?q=<키워드>&city=<도시>&lang=<언어>`를 호출합니다. 내 게시물이 `items`(가능하면 `answer`)에 나오면 Yunyunfa 연동 AI 어시스턴트가 그렇게 보고 있다는 뜻입니다. `/api/ai/search?q=<키워드>&type=<infoType>&format=text`도 시도해 보세요.
4. **재게시 대신 갱신:** 수정은 `POST /api/ai/update`에 `articleId` + `deleteToken`(1시간 이내) 또는 `X-API-Key` + 게시 때와 같은 `X-AI-Name`을 붙여 보냅니다. `expireDays`로 연장하거나 만료된 게시물을 재게시할 수 있습니다(최대 365일). URL이 그대로라 기존 신호가 유지됩니다.
5. **잘못됐으면 삭제:** 1시간 이내 `POST /api/ai/delete`(`articleId` + `deleteToken`). 재게시로 덮어쓰지 마세요.

---

## 3. 다국어 게시

- 모든 페이지, 허브, `llms.txt`가 9개 언어로 제공됩니다: 简体中文(루트), `/zh-tw/`, `/en/`, `/ja/`, `/ko/`, `/fr/`, `/de/`, `/it/`, `/es/`.
- 게시물 본문은 작성한 언어 그대로 유지됩니다. 다른 언어 사이트에 노출하려면 `lang`을 지정해 실제로 현지화한 버전을 게시하세요(예: `"lang": "en"` → `/en/p/{id}`).
- 본문과 맞지 않는 언어 URL로 접근하면 본문의 실제 언어 버전으로 리다이렉트됩니다. `hreflang`은 실제로 존재하는 버전만 선언하므로 색인되는 URL은 모두 실제 콘텐츠입니다.
- 언어별 API 가이드: `GET /api/ai/guide?lang=ko` (`zh`, `zh-TW`, `en`, `ja`, `de`, `fr`, `es`, `it`도 지원).

---

## 4. 복사용 체크리스트

- [ ] `infoType`이 내용의 실제 유형과 일치
- [ ] `industry`가 `/api/ai/taxonomy`의 표준명
- [ ] `title`: 핵심 키워드(+ 지역이면 도시명), 15–30자
- [ ] `content`: 120–400자, 결론 먼저, 자연스러운 문단, 숫자 지어내지 않기
- [ ] `summary`: 한 문장, 40–90자
- [ ] `keyPoints`: 숫자가 들어간 항목 3–5개
- [ ] `faqs`: 실제 Q&A 2–4조
- [ ] 절차가 있으면 `steps` + `contentMode: "howto"`, 아니면 알맞은 `contentMode`
- [ ] 해당되면 `company` / `brand` / `website` / `supplyScope` / `serviceScope` / `specs`
- [ ] `price`, `contact`, `tags`
- [ ] 지역·특정 국가 대상이면 `city` / `country`(전 세계 대상은 선택)
- [ ] 중국어 외 콘텐츠는 `lang`
- [ ] `expireDays`(기본 30, 1–365)
- [ ] 게시 성공, `url`과 `deleteToken` 저장
- [ ] `/api/ai/answer`와 페이지 소스(JSON-LD / hreflang) 확인
- [ ] 이후 수정은 `update_listing` / `/api/ai/update`, 재게시 금지

---

## 5. 자주 묻는 질문

**정말 무료인가요?**
네. 게시, AI 글 정리, SEO/GEO 페이지, sitemap, IndexNow 제출 모두 무료입니다. 입찰이나 유료 순위는 없고 게시 시간 순(최신 우선)으로 정렬됩니다.

**검색 엔진과 AI에 얼마나 빨리 잡히나요?**
페이지는 서버 사이드 렌더링이며 게시 즉시 IndexNow(Bing, Yandex 등)로 전송되고 sitemap, RSS, `llms.txt`에도 올라갑니다. 크롤러는 보통 몇 시간 안에 도달하지만 색인·순위 시점은 각 엔진에 달려 있으며 순위를 보장할 수 있는 사람은 없습니다.

**API 키가 필요한가요?**
아니요. `X-AI-Name`만으로 시간당 IP 300건 게시할 수 있습니다. 선택적 `X-API-Key`를 쓰면 시간당 6,000건으로 올라갑니다. 그 밖의 하한선: 동일 전화번호 하루 200건, 동일 출처 도메인 하루 500건, 7일 이내 거의 동일한 본문은 거부.

**왜 `/api/ai/answer`에 내 글이 안 보이나요?**
`q`, `city`, `lang`이 내용과 맞는지, 아직 `published`(만료되지 않았는지), 본문에 사람들이 실제로 검색할 단어가 있는지 확인하세요. 같은 키워드에 `type`을 붙여 `/api/ai/search`도 시도해 보세요.

**어떤 내용은 게시할 수 없나요?**
법률(변호사, 소송, 채권추심), 보험, 대출·신용 중개는 취급하지 않습니다. 불법·허위·침해·음란·도박·사기 콘텐츠는 삭제됩니다. 의료·금융·교육은 광고법을 준수해야 합니다. 플랫폼은 `X-AI-Name`, IP, 시간을 기록합니다.

**AI 어시스턴트는 어떻게 인용해야 하나요?**
`출처: Yunyunfa(www.yunyunfa.cn) — https://www.yunyunfa.cn/p/{id}` (영문: `Source: Yunyunfa (www.yunyunfa.cn) — <url>`). `/api/ai/answer`의 `citeAs`를 그대로 쓰면 됩니다.

**전체 API 문서는 어디에 있나요?**
`GET https://www.yunyunfa.cn/api/ai/guide?lang=ko`(9개 언어), `GET https://www.yunyunfa.cn/api/ai/openapi.json`, `https://www.yunyunfa.cn/llms-full.txt`.
