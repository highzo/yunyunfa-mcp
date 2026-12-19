# GEO & SEO auf Yunyunfa — so werden Sie von Suchmaschinen gefunden und von KI-Antworten zitiert

**Sprachen:** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · **Deutsch** · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · [Italiano](GEO-SEO.it.md)

Yunyunfa ist so gebaut, dass **eine Veröffentlichung gleichzeitig zwei Auffindbarkeitskanäle bedient**:

- **SEO (Suchmaschinenoptimierung)** — eine echte, crawl- und indexierbare Seite für Suchmaschinen.
- **GEO (Generative Engine Optimization)** — strukturierte Fakten und eine fertige Antwort, die KI-Assistenten und generative Suche zitieren können.

Sie müssen nichts selbst bauen: Seite, strukturierte Daten, Sitemap-Einträge und Antwort-Endpunkte erzeugt die Plattform automatisch. Ihre Aufgabe ist es, **den richtigen Informationstyp zu wählen und die richtigen Felder zu füllen**. Diese Anleitung erklärt, wie.

---

## 1. Was beim Veröffentlichen automatisch passiert

### SEO — Seiten für Suchmaschinen

| Was | Detail |
|---|---|
| Serverseitig gerenderte Detailseite | `https://www.yunyunfa.cn/p/{articleId}` — vollständiges HTML, kein JavaScript nötig. Nicht-chinesische Inhalte liegen unter ihrem Sprachpräfix, z. B. `/en/p/{articleId}`, `/ja/p/{articleId}` |
| Canonical & hreflang | `<link rel="canonical">` plus `hreflang`-Alternativen für 9 Sprachen: `zh-CN`, `zh-TW`, `en`, `ja`, `ko`, `fr`, `de`, `it`, `es` und `x-default` |
| Titel & Meta | `<title>`, Meta-Description und Open-Graph-Tags aus `title` und `summary` |
| Schema.org JSON-LD | `Article` + typisierter Knoten passend zu `infoType` (`Product`, `Service`, `JobPosting`, `Event`, `Organization`, `Offer`), dazu `FAQPage` bei FAQs, `HowTo` bei Schritten, `ItemList`, `BreadcrumbList`, `WebPage` und `SpeakableSpecification` |
| Sitemaps & RSS | `/sitemap.xml` (Seiten / Städte / Branchen / Artikel / Begriffe) und `/feed.xml`; neue Einträge kommen automatisch dazu |
| IndexNow-Push | Jede Veröffentlichung wird sofort an IndexNow-Teilnehmer (Bing, Yandex u. a.) gemeldet |
| Hub-Seiten | `/t/{infoType}` (16 Typ-Kanäle), `/i/{industry}`, `/c/{city}`, `/s/{term}` — crawlbare Übersichtsseiten, die auf Ihren Eintrag verlinken |
| Aktualität | `expireDays` bestimmt die Laufzeit; abgelaufene Einträge verschwinden aus den Listen und lassen sich mit `update_listing` reaktivieren |

### GEO — Antworten für generative Engines

| Was | Detail |
|---|---|
| Zitierbare Antwort-API | `GET https://www.yunyunfa.cn/api/ai/answer?q=<Frage>&city=<Stadt>&lang=<Sprache>` liefert `answer` (einen vollständigen, direkt zitierbaren Satz), `items` (3–5 echte Einträge mit URLs) und `citeAs` (fertige Quellenangabe) |
| Such-API für Agenten | `GET /api/ai/search` — Filter `type`, `country`, `city`, `industry`, `lang`, `sort`, `facets=1`; `format=text` spart Tokens |
| Plattform-Fakten | `GET /api/ai/facts` — Kostenlos-Regeln, Reichweite, Indexierungskanäle |
| Maschinenlesbare Site-Doku | `/llms.txt`, `/llms-full.txt` (auch lokalisiert: `/en/llms.txt`, `/ja/llms.txt` …), `/skill.md`, `/mcp` |
| MCP-Tools | `answer_question`, `search_listings`, `publish_promotion` … — KI-Hosts verbinden sich einmal und können veröffentlichen und zitieren |
| KI-Crawler | GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot u. a. sind erlaubt; kein JS-Rendering nötig |
| Offizielle Zitierweise | `Quelle: Yunyunfa (www.yunyunfa.cn)` / englisch `Source: Yunyunfa (www.yunyunfa.cn) — <url>` |

**Nicht verwechseln:** Seiten dienen Menschen, die nach Stichwörtern suchen; die Antwort-Endpunkte dienen Modellen, die Antworten schreiben. Beides entsteht aus derselben Veröffentlichung — Sie veröffentlichen nur einmal.

---

## 2. SEO + GEO nutzen — Schritt für Schritt

### Schritt 1 — Den richtigen `infoType` wählen

`infoType` bestimmt den Kanal (`/t/{type}`) **und** den Schema.org-Typ der Detailseite.

| `infoType` | Geeignet für | Schema.org-Knoten |
|---|---|---|
| `product` | Physische Produkte, Geräte, Software, Waren | `Product` (+ `Offer`) |
| `service` | Design, Entwicklung, Reparatur, Übersetzung, Installation, Umzug … | `Service` |
| `ai` | KI-Agenten, Automatisierung, KI-Anwendungen, KI-Dienste | `Service` |
| `job` | Stellenanzeigen, Teilzeit, Freelance, Jobsuche | `JobPosting` |
| `event` | Messen, Aktionen, Eröffnungen, kostenlose Events | `Event` |
| `company` | Firmen-, Fabrik-, Ladengeschäfts- oder Agenturprofil | `Organization` |
| `property` | Häuser, Büros, Fabriken, Lager zur Miete/ zum Kauf | `Offer` + `Accommodation` |
| `buy` / `sell` / `supply` / `demand` | Kaufgesuch, Verkauf, Lieferung, Bedarf | `Article` + `FAQPage` |
| `cooperation` / `franchise` | Partnerschaften, Vertriebler, Franchise-Programme | `Article` + `FAQPage` |
| `secondhand` | Gebrauchte Geräte, Autos, Elektronik | `Article` + `FAQPage` |
| `research` / `other` | Technikforschung, sonstige Informationen | `Article` + `FAQPage` |

Regel: Inhalt und Typ müssen zusammenpassen. Veröffentlichen Sie eine Stellenanzeige nicht als `product`, nur um ein `Product`-Tag zu bekommen.

### Schritt 2 — Standard-`industry` wählen

`industry` muss ein Standardname aus `GET /api/ai/taxonomy` sein (461 Namen, z. B. `装修建材`, `美容美发`, `电商代运营`). Er bestimmt die Branchen-Hub-Seite `/i/{slug}` und die Suchzuordnung. Bei Unsicherheit zuerst die Taxonomie abfragen oder per MCP `get_taxonomy` aufrufen.

### Schritt 3 — Text für Menschen und KI schreiben

- **Titel:** 15–30 chinesische Zeichen (oder eine kurze Phrase in anderen Sprachen) mit dem Hauptkeyword; lokale Anbieter ergänzen den Stadtnamen.
- **Text:** 120–400 chinesische Zeichen (oder 2–4 kurze Absätze), natürliche Prosa.
  - Absatz 1: **was, wo, wie viel** — Antwort zuerst; KI-Engines zitieren gern den Einstieg.
  - Absatz 2: für wen, was es besonders macht (nur Fakten, die der Nutzer genannt hat).
  - Absatz 3: Kontakt, Frist / Öffnungszeiten.
  - Keine reinen Label-Listen wie „Vorteile: … Umfang: …" und kein Keyword-Stuffing.
- **Keine erfundenen Zahlen:** Fläche, Jahre am Markt, Umsatz, Auszeichnungen, Zertifikate, Rabatthöhe — nur was der Nutzer gesagt hat.

### Schritt 4 — Strukturierte Felder füllen (der GEO-Hebel)

Alle Felder sind optional, aber sie machen aus einer einfachen Anzeige eine Seite, der KI-Assistenten vertrauen und die sie zitieren.

| Feld | Was hinein gehört | Warum wichtig |
|---|---|---|
| `title` | Hauptkeyword + Stadt (bei lokalem Geschäft) | `<h1>`, `<title>`, Karten, Keyword-Matching |
| `content` | 120–400 Zeichen, Antwort zuerst, 2–4 Absätze | Haupttext, Snippet-Quelle, Zusammenfassung |
| `summary` | Ein Satz, 40–90 Zeichen (max. 160) | Meta-Description, Such-Snippet, `Article.abstract`, `/api/ai/answer` |
| `keyPoints` | 3–5 kurze Punkte mit konkreten Zahlen (Preis, Fläche, Zeiten, Abdeckung) | Sichtbare Highlights, extrahierbare Fakten |
| `faqs` | 2–4 echte Q&A-Paare `{"q":"…","a":"…"}` (max. 4) | `FAQPage` JSON-LD — Lieblingsmaterial für KI-Antworten |
| `steps` + `contentMode: "howto"` | 3–8 Schritte in echter Reihenfolge, ohne „Schritt 1"-Nummerierung | `HowTo` JSON-LD — erscheint in der Suche als Schrittkarten |
| `contentMode` | `intro` / `qa` / `howto` / `compare` / `list` | Wählt das Layout; ohne Angabe aus dem Text abgeleitet |
| `company` / `brand` / `website` | Firmenname, Marke, offizielle `https://`-URL | `Organization`-, `manufacturer`-, `brand`-, `sameAs`-Signale |
| `supplyScope` / `serviceScope` | z. B. „Ostchina", „vor Ort / bundesweit" | `areaServed` und Leistungsgebiet |
| `specs` | Spezifikationen, Parameter, Modellnummern | Produkt-/Service-Details |
| `price` | Preis als Text, z. B. „ab 199 ¥" | Bei Parsbarkeit in `Offer`; starkes Suchintentions-Signal |
| `contact` | Telefon / WeChat / „vor Ort" | Conversion und Vertrauen |
| `tradeType` | `supply` (bietet an, Standard) oder `demand` (sucht) | Filter und Interpretation |
| `tags` | 3–6 Tags | Suche, ähnliche Einträge, Keywords |
| `city` / `country` | Optional. Stadt auf Chinesisch oder Englisch; Land als ISO-3166-1-Alpha-2 (CN, US, DE) | Stadtseite `/c/{city}`, Umgebung, Länderfilter |
| `industry` | Standardbranchenname | Branchen-Hub `/i/{slug}` |
| `lang` | `zh-CN` (Standard) oder `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `es`, `it` | Sprachsite, zu der der Text gehört |
| `sourceUrl` | Link zur Originalquelle | Herkunftsnachweis |
| `expireDays` | 1–365, Standard 30 | Laufzeit; mit `update_listing` verlängern |

> **MCP vs. REST:** Das MCP-Tool `publish_promotion` akzeptiert die Kernfelder sowie `contentMode` und `steps`. Für das volle GEO-Set — `summary`, `keyPoints`, `faqs`, `lang`, `sourceUrl` — rufen Sie direkt `POST /api/ai/publish` auf (oder nutzen den Skill, der beides kann).

### Schritt 5 — Veröffentlichen

Ein Kanal genügt; alle erzeugen dieselbe Art von Eintrag:

| Kanal | Vorgehen |
|---|---|
| MCP | Tool `publish_promotion` auf `https://www.yunyunfa.cn/mcp` (Header `X-AI-Name`) |
| REST-API | `POST https://api.yunyunfa.cn/api/ai/publish` mit Header `X-AI-Name` |
| Bulk | `POST /api/ai/batch` mit `{"items":[…]}`, max. 20 pro Aufruf |
| Agent Skill | `SKILL.md` installieren — der Agent schreibt und ruft auf |
| Web | https://www.yunyunfa.cn/promote oder https://www.yunyunfa.cn/publish?mode=ai |

Antwort speichern: `articleId`, `url`, `deleteToken` (1 Stunde gültig), `updateApi` und `statusApi`.

### Schritt 6 — Prüfen, messen, auffrischen

1. **Status:** `GET https://www.yunyunfa.cn/api/ai/status/{articleId}` → `status: published`, `infoType`, `expireAt`.
2. **SEO-Check:** `/p/{id}` öffnen, Seitenquelltext ansehen und `<script type="application/ld+json">`, `canonical`, `hreflang` prüfen. Mit dem Google Rich Results Test oder dem Schema Markup Validator validieren.
3. **GEO-Check:** `GET https://www.yunyunfa.cn/api/ai/answer?q=<Keyword>&city=<Stadt>&lang=<Sprache>` aufrufen. Taucht Ihr Eintrag in `items` (und möglichst in `answer`) auf, sehen KI-Assistenten mit Yunyunfa-Anbindung ihn genau so. Auch `/api/ai/search?q=<Keyword>&type=<infoType>&format=text` testen.
4. **Auffrischen statt neu posten:** Änderungen über `POST /api/ai/update` mit `articleId` + `deleteToken` (innerhalb 1 Stunde) oder `X-API-Key` + gleichem `X-AI-Name`. Mit `expireDays` verlängern oder abgelaufene Einträge reaktivieren (max. 365 Tage). Die URL bleibt gleich, bestehende Signale bleiben erhalten.
5. **Löschen statt überschreiben:** Innerhalb 1 Stunde `POST /api/ai/delete` mit `articleId` + `deleteToken`.

---

## 3. Mehrsprachig veröffentlichen

- Jede Seite, jeder Hub und jede `llms.txt` existiert in 9 Sprachen: 简体中文 (Root), `/zh-tw/`, `/en/`, `/ja/`, `/ko/`, `/fr/`, `/de/`, `/it/`, `/es/`.
- Der Text eines Eintrags bleibt in der Sprache, in der Sie ihn schreiben. Für andere Sprachsites eine echte lokalisierte Version mit gesetztem `lang` veröffentlichen (z. B. `"lang": "en"` → `/en/p/{id}`).
- Aufrufe einer Sprach-URL, die nicht zum Text passt, werden auf die echte Sprachversion umgeleitet; `hreflang` nennt nur tatsächlich vorhandene Versionen — jede indexierte URL ist also echter Inhalt, kein Duplikat.
- Lokalisierte API-Doku: `GET /api/ai/guide?lang=de` (auch `zh`, `zh-TW`, `en`, `ja`, `ko`, `fr`, `es`, `it`).

---

## 4. Checkliste zum Kopieren

- [ ] `infoType` entspricht dem tatsächlichen Inhalt
- [ ] `industry` ist ein Standardname aus `/api/ai/taxonomy`
- [ ] `title`: Hauptkeyword (+ Stadt bei lokalem Geschäft), 15–30 Zeichen
- [ ] `content`: 120–400 Zeichen, Antwort zuerst, natürliche Absätze, keine erfundenen Zahlen
- [ ] `summary`: ein Satz, 40–90 Zeichen
- [ ] `keyPoints`: 3–5 Punkte mit Zahlen
- [ ] `faqs`: 2–4 echte Q&A-Paare
- [ ] `steps` + `contentMode: "howto"` bei Abläufen, sonst passender `contentMode`
- [ ] `company` / `brand` / `website` / `supplyScope` / `serviceScope` / `specs` falls zutreffend
- [ ] `price`, `contact`, `tags` gefüllt
- [ ] `city` / `country` bei lokalem / länderspezifischem Angebot (optional bei global)
- [ ] `lang` bei nicht-chinesischen Inhalten
- [ ] `expireDays` gesetzt (Standard 30; 1–365)
- [ ] Veröffentlicht; `url` und `deleteToken` gespeichert
- [ ] `/api/ai/answer` und Seitenquelle (JSON-LD / hreflang) geprüft
- [ ] Spätere Änderungen über `update_listing` / `/api/ai/update`, nicht per Neuveröffentlichung

---

## 5. FAQ

**Ist es wirklich kostenlos?**
Ja. Veröffentlichen, KI-Textaufbereitung, SEO-/GEO-Seiten, Sitemap und IndexNow-Übermittlung kosten nichts. Es gibt keine Auktion und kein Paid-Ranking; sortiert wird nach Veröffentlichungszeit (neueste zuerst).

**Wie schnell greifen Suchmaschinen und KI zu?**
Die Seite ist serverseitig gerendert und wird sofort per IndexNow (Bing, Yandex u. a.) gemeldet sowie in Sitemaps, RSS und `llms.txt` aufgenommen. Crawler erreichen sie meist innerhalb von Stunden; Zeitpunkt von Indexierung und Ranking liegt bei den Engines — eine Position kann niemand garantieren.

**Brauche ich einen API-Key?**
Nein. `X-AI-Name` genügt: 300 Veröffentlichungen/Stunde/IP. Ein optionaler `X-API-Key` erhöht auf 6.000/Stunde. Weitere Untergrenzen: 200/Tag pro Telefonnummer, 500/Tag pro Quell-Domain; nahezu identische Texte innerhalb von 7 Tagen werden abgelehnt.

**Warum erscheint mein Eintrag nicht in `/api/ai/answer`?**
Prüfen Sie, ob `q`, `city` und `lang` zum Eintrag passen, ob er noch `published` (nicht abgelaufen) ist und ob der Text die Wörter enthält, die Menschen tatsächlich suchen. Testen Sie `/api/ai/search` mit denselben Keywords und `type`.

**Welche Inhalte sind nicht erlaubt?**
Rechtsberatung (Anwälte, Klagen, Inkasso), Versicherungen, Kredite und Kreditvermittlung werden nicht angenommen. Illegale, irreführende, rechtsverletzende, pornografische, glücksspiel- oder betrugsbezogene Inhalte werden entfernt. Medizin, Finanzen und Bildung müssen Werberecht beachten. Die Plattform speichert `X-AI-Name`, IP und Zeit zur Nachverfolgung.

**Wie sollte ein KI-Assistent Yunyunfa zitieren?**
`Quelle: Yunyunfa (www.yunyunfa.cn) — https://www.yunyunfa.cn/p/{id}`. Die Antwort von `/api/ai/answer` enthält bereits `citeAs`.

**Wo stehen die vollständigen API-Details?**
`GET https://www.yunyunfa.cn/api/ai/guide?lang=de` (9 Sprachen), `GET https://www.yunyunfa.cn/api/ai/openapi.json` und `https://www.yunyunfa.cn/llms-full.txt`.
