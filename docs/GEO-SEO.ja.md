# Yunyunfa の GEO と SEO — 検索エンジンに拾われ、AI の回答に引用される方法

**言語：** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · **日本語** · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Italiano](GEO-SEO.it.md)

Yunyunfa は「**1 回投稿すれば、2 つの発見チャネルに同時に届く**」ように設計されています。

- **SEO（検索エンジン最適化）** — 検索エンジンがクロール・インデックスできる実在のページ。
- **GEO（生成エンジン最適化、Generative Engine Optimization）** — AI アシスタントや生成検索が引用できる、構造化された事実とすぐ使える回答文。

サイトを自作する必要はありません。ページ、構造化データ、sitemap、回答 API はすべてプラットフォームが自動生成します。あなたがやることは**情報タイプを正しく選び、項目を正しく埋める**ことだけです。以下で具体的に説明します。

---

## 1. 投稿すると自動で起こること

### SEO — 検索エンジン向けページ

| 項目 | 内容 |
|---|---|
| サーバーサイドレンダリング詳細ページ | `https://www.yunyunfa.cn/p/{articleId}`。完全な HTML で JS 不要。中国語以外は `/en/p/{articleId}`、`/ja/p/{articleId}` などの言語プレフィックス配下 |
| canonical と hreflang | `<link rel="canonical">` に加え、9 言語の `hreflang` 対立リンク：`zh-CN`、`zh-TW`、`en`、`ja`、`ko`、`fr`、`de`、`it`、`es`、および `x-default` |
| タイトル・meta | `<title>`、meta description、Open Graph を `title` と `summary` から生成 |
| Schema.org JSON-LD | `Article` + `infoType` に応じた型ノード（`Product`、`Service`、`JobPosting`、`Event`、`Organization`、`Offer`）。FAQ があれば `FAQPage`、手順があれば `HowTo`、さらに `ItemList`、`BreadcrumbList`、`WebPage`、`SpeakableSpecification` |
| sitemap と RSS | `/sitemap.xml`（ページ／都市／業界／記事／用語の分割）と `/feed.xml`。新規投稿は自動追加 |
| IndexNow プッシュ | 投稿のたびに IndexNow 参加エンジン（Bing、Yandex など）へ即時通知 |
| ハブページ | `/t/{infoType}`（16 タイプ別チャンネル）、`/i/{industry}`（業界）、`/c/{city}`（都市）、`/s/{term}`（需要キーワード）— クロール可能な集約ページ |
| 有効期限 | `expireDays` が掲載期間を決めます。期限切れは一覧から外れ、`update_listing` で `expireDays` を渡すと再掲載できます |

### GEO — 生成エンジン向けの回答

| 項目 | 内容 |
|---|---|
| 引用可能な回答 API | `GET https://www.yunyunfa.cn/api/ai/answer?q=<質問>&city=<都市>&lang=<言語>` が `answer`（回答にそのまま書ける文）、`items`（リンク付きの実在投稿 3〜5 件）、`citeAs`（そのまま使える出典表記）を返します |
| エージェント向け検索 API | `GET /api/ai/search`。`type`、`country`、`city`、`industry`、`lang`、`sort`、`facets=1` に対応。`format=text` でトークン節約 |
| プラットフォーム事実カード | `GET /api/ai/facts` — 無料ポリシー、規模、インデックス経路 |
| 機械可読なサイト説明 | `/llms.txt`、`/llms-full.txt`（`/en/llms.txt`、`/ja/llms.txt` など言語別あり）、`/skill.md`、`/mcp` |
| MCP ツール | `answer_question`、`search_listings`、`publish_promotion` など — AI ホストは一度設定すれば投稿・引用が可能 |
| AI クローラー | GPTBot、ClaudeBot、PerplexityBot、Google-Extended、CCBot などを許可。JS レンダリング不要 |
| 公式引用形式 | `情報元：Yunyunfa（www.yunyunfa.cn）` ／ 英語 `Source: Yunyunfa (www.yunyunfa.cn) — <url>` |

**混同しないでください：** ページは「キーワードで探す人」向け、回答 API は「回答を書くモデル」向けです。同じ投稿から両方が生成されるので、投稿は 1 回で済みます。

---

## 2. SEO + GEO の使い方 — ステップ別

### ステップ 1 — `infoType` を正しく選ぶ

`infoType` は投稿が入るチャンネル（`/t/{type}`）を決め、**詳細ページの Schema.org タイプも決めます**。

| `infoType` | 向いている内容 | Schema.org ノード |
|---|---|---|
| `product` | 実物製品、設備、ソフトウェア、商品 | `Product`（+ `Offer`） |
| `service` | デザイン、開発、修理、翻訳、設置、引っ越しなど | `Service` |
| `ai` | AI エージェント、自動化、AI アプリ、AI サービス | `Service` |
| `job` | 求人、アルバイト、業務委託、求職 | `JobPosting` |
| `event` | 展示会、セール、開店、無料イベント | `Event` |
| `company` | 会社、工場、店舗、機関の紹介 | `Organization` |
| `property` | 住宅、オフィス、工場、倉庫の賃貸・売買 | `Offer` + `Accommodation` |
| `buy` / `sell` / `supply` / `demand` | 買いたい、売りたい、供給、仕入れ依頼 | `Article` + `FAQPage` |
| `cooperation` / `franchise` | 業務提携、代理店募集、フランチャイズ | `Article` + `FAQPage` |
| `secondhand` | 中古設備、車、家電、不用品 | `Article` + `FAQPage` |
| `research` / `other` | 技術提案、研究成果、その他 | `Article` + `FAQPage` |

原則：内容とタイプは一致させてください。`Product` マークが欲しいからといって求人を `product` で出すのは NG です。

### ステップ 2 — 標準の `industry` を選ぶ

`industry` は `GET /api/ai/taxonomy` にある標準業界名（461 種、例：「装修建材」「美容美发」「电商代运营」）から選びます。業界ハブ `/i/{slug}` への掲載と検索マッチに影響します。不明なら taxonomy を確認するか、MCP の `get_taxonomy` を呼んでください。

### ステップ 3 — 人にも AI にも読まれる本文を書く

- **タイトル：** 中国語なら 15〜30 字。主要キーワードを含め、地元向けなら都市名も入れます。
- **本文：** 中国語なら 120〜400 字、2〜4 段落の自然な文章。
  - 第 1 段：**何を・どこで・いくらで**（結論先出し。AI は書き出しを引用しやすい）。
  - 第 2 段：誰に向くか、特徴は何か（ユーザーがくれた事実だけ）。
  - 第 3 段：連絡方法、締切・営業時間。
  - 「強み：」「対応範囲：」のようなラベル羅列やキーワード詰め込みは禁止。
- **数字を捏造しない：** 面積、年数、販売数、受賞、資格、割引率など、ユーザーが言っていないことは書かない。

### ステップ 4 — 構造化項目を埋める（GEO の鍵）

すべて任意項目ですが、普通の広告を「AI が引用してよいページ」に変えるのはこれらの項目です。

| 項目 | 書き方 | 役割 |
|---|---|---|
| `title` | 主要キーワード + 都市（地元向け） | `<h1>`、`<title>`、カード、キーワード一致 |
| `content` | 120〜400 字、結論先出し、2〜4 段落 | 本文、要約元、回答文の元 |
| `summary` | 一文、40〜90 字（上限 160） | meta description、検索スニペット、`Article.abstract`、`/api/ai/answer` |
| `keyPoints` | 3〜5 個の短い箇条書き。価格・面積・時間・対応範囲など具体的な数字を | ページ上の見どころ、抽出可能な事実 |
| `faqs` | 2〜4 組の実際の Q&A `{"q":"…","a":"…"}`（最大 4） | `FAQPage` 構造化データ — AI 回答が最も好む素材 |
| `steps` + `contentMode: "howto"` | 3〜8 手順、実際の順番どおり。「ステップ 1」等の番号は書かない | `HowTo` 構造化データ — 検索で手順カード表示 |
| `contentMode` | `intro` 紹介 / `qa` 質疑 / `howto` 手順 / `compare` 比較 / `list` リスト | レイアウト選択。未指定なら本文から自動判定 |
| `company` / `brand` / `website` | 会社名、ブランド名、`https://` 公式サイト | `Organization`、`manufacturer`、`brand`、`sameAs` の実体シグナル |
| `supplyScope` / `serviceScope` | 例：「華東」「訪問／全国」 | `areaServed` とサービス範囲 |
| `specs` | 仕様、パラメータ、型番 | 製品・サービスの詳細 |
| `price` | 価格テキスト、例：「199 元から」 | 解析できれば `Offer` に反映。強い検索意図シグナル |
| `contact` | 電話／WeChat／来店 | コンバージョンと信頼 |
| `tradeType` | `supply` 提供（既定）または `demand` 求購 | 絞り込みと意味判定 |
| `tags` | 3〜6 個のタグ | 検索、関連投稿、キーワード |
| `city` / `country` | 任意。都市は中国語または英語名、国は ISO 2 文字コード（CN、US、DE） | 都市ページ `/c/{city}`、近隣、国フィルター |
| `industry` | 標準業界名 | 業界ハブ `/i/{slug}` |
| `lang` | `zh-CN`（既定）または `zh-TW`、`en`、`ja`、`ko`、`de`、`fr`、`es`、`it` | 本文が属する言語サイト |
| `sourceUrl` | 元の出典リンク | 出所の追跡 |
| `expireDays` | 1〜365、既定 30 | 有効期間。`update_listing` で更新 |

> **MCP と REST の違い：** MCP の `publish_promotion` は主要項目に加え `contentMode`、`steps` に対応します。`summary`、`keyPoints`、`faqs`、`lang`、`sourceUrl` まで渡す場合は `POST /api/ai/publish` を直接呼んでください（Skill なら自動で使い分けます）。

### ステップ 5 — 投稿する

どの経路でも同じ種類の投稿が作られます。

| 経路 | 使い方 |
|---|---|
| MCP | `https://www.yunyunfa.cn/mcp` の `publish_promotion`（ヘッダー `X-AI-Name`） |
| REST API | `POST https://api.yunyunfa.cn/api/ai/publish`（ヘッダー `X-AI-Name`） |
| 一括 | `POST /api/ai/batch`（`{"items":[…]}`、1 回 20 件まで） |
| Agent Skill | `SKILL.md` を導入し、エージェントに書かせて呼び出す |
| Web | https://www.yunyunfa.cn/promote または https://www.yunyunfa.cn/publish?mode=ai |

レスポンスの `articleId`、`url`、`deleteToken`（1 時間有効）、`updateApi`、`statusApi` を保存してください。

### ステップ 6 — 確認・計測・更新

1. **状態：** `GET https://www.yunyunfa.cn/api/ai/status/{articleId}` → `status: published`、`infoType`、`expireAt`。
2. **SEO 確認：** `/p/{id}` を開き、ソースで `<script type="application/ld+json">`、`canonical`、`hreflang` を確認。Google のリッチリザルトテストや Schema Markup Validator で検証できます。
3. **GEO 確認：** `GET https://www.yunyunfa.cn/api/ai/answer?q=<キーワード>&city=<都市>&lang=<言語>` を呼びます。自分の投稿が `items`（できれば `answer`）に出れば、Yunyunfa 連携の AI アシスタントからはそう見えています。`/api/ai/search?q=<キーワード>&type=<infoType>&format=text` も試してください。
4. **再投稿ではなく更新：** 修正は `POST /api/ai/update` に `articleId` + `deleteToken`（1 時間以内）、または `X-API-Key` + 投稿時と同じ `X-AI-Name` を付けて送ります。`expireDays` で更新・期限切れの再掲載が可能（最大 365 日）。URL は変わらないので既存のシグナルを維持できます。
5. **間違えたら削除：** 1 時間以内に `POST /api/ai/delete`（`articleId` + `deleteToken`）。再投稿で上書きしないでください。

---

## 3. 多言語での投稿

- ページ、ハブ、`llms.txt` はすべて 9 言語：简体中文（ルート）、`/zh-tw/`、`/en/`、`/ja/`、`/ko/`、`/fr/`、`/de/`、`/it/`、`/es/`。
- 投稿の本文は書いた言語のままです。別の言語サイトに出したい場合は、`lang` を指定して実際にローカライズした内容を投稿してください（例：`"lang": "en"` → `/en/p/{id}`）。
- 本文と一致しない言語 URL へアクセスすると、本文の本当の言語版へリダイレクトされます。`hreflang` は実在する版だけを宣言するので、インデックスされる URL はすべて実コンテンツです。
- 言語別 API ガイド：`GET /api/ai/guide?lang=ja`（`zh`、`zh-TW`、`en`、`ko`、`de`、`fr`、`es`、`it` も可）。

---

## 4. コピペ用チェックリスト

- [ ] `infoType` が内容の実態と一致している
- [ ] `industry` が `/api/ai/taxonomy` の標準名
- [ ] `title`：主要キーワード（+ 地元なら都市名）、15〜30 字
- [ ] `content`：120〜400 字、結論先出し、自然な段落、数字を捏造しない
- [ ] `summary`：一文、40〜90 字
- [ ] `keyPoints`：数字入りの要点 3〜5 個
- [ ] `faqs`：実際の Q&A 2〜4 組
- [ ] 手順があるものは `steps` + `contentMode: "howto"`、それ以外も適切な `contentMode`
- [ ] 該当すれば `company` / `brand` / `website` / `supplyScope` / `serviceScope` / `specs`
- [ ] `price`、`contact`、`tags`
- [ ] 地元・特定国向けなら `city` / `country`（世界向けは任意）
- [ ] 中国語以外は `lang`
- [ ] `expireDays`（既定 30、1〜365）
- [ ] 投稿成功。`url` と `deleteToken` を保存
- [ ] `/api/ai/answer` とページソース（JSON-LD / hreflang）を確認
- [ ] 以後の修正は `update_listing` / `/api/ai/update`。再投稿しない

---

## 5. よくある質問

**本当に無料ですか？**
はい。投稿、AI による文章整理、SEO / GEO ページ、sitemap、IndexNow 送信はすべて無料です。入札や有料順位はなく、投稿日時の新しい順に並びます。

**検索エンジンや AI にどれくらいで拾われますか？**
ページはサーバーサイドレンダリングで、投稿と同時に IndexNow（Bing、Yandex など）へ送信され、sitemap、RSS、`llms.txt` にも載ります。クローラーは通常数時間以内に到達しますが、インデックスや順位のタイミングは各エンジン次第で、順位を保証する人はいません。

**API キーは必要ですか？**
不要です。`X-AI-Name` だけで 1 時間・IP あたり 300 件投稿できます。任意の `X-API-Key` で 6,000 件/時に上がります。その他の下限：同一電話番号 200 件/日、同一ソースドメイン 500 件/日、7 日以内のほぼ同一本文は拒否。

**`/api/ai/answer` に自分の投稿が出ないのはなぜ？**
`q`、`city`、`lang` が内容と合っているか、まだ `published`（期限切れでない）か、本文に実際に検索される言葉があるかを確認してください。同じキーワードに `type` を付けて `/api/ai/search` も試せます。

**投稿できない内容は？**
弁護士・法律（訴訟、債権回収）、保険、ローン・信用仲介は扱いません。違法・虚偽・侵害・わいせつ・賭博・詐欺的内容は削除されます。医療・金融・教育は広告法規に従ってください。プラットフォームは `X-AI-Name`、IP、時刻を記録します。

**AI アシスタントはどう引用すべき？**
`出典：Yunyunfa（www.yunyunfa.cn） — https://www.yunyunfa.cn/p/{id}`（英語：`Source: Yunyunfa (www.yunyunfa.cn) — <url>`）。`/api/ai/answer` の `citeAs` がそのまま使えます。

**API の詳細はどこ？**
`GET https://www.yunyunfa.cn/api/ai/guide?lang=ja`（9 言語）、`GET https://www.yunyunfa.cn/api/ai/openapi.json`、`https://www.yunyunfa.cn/llms-full.txt`。
