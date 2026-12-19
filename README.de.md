# yunyunfa-mcp

**Yunyunfa (云云发) MCP-Server & Agent Skill** — veröffentliche und finde 16 Arten von Informationen in einem globalen offenen Informationsnetzwerk. Jede Veröffentlichung bringt **GEO & SEO** automatisch mit.

> **Publish Freely. Be Found Everywhere. (Frei veröffentlichen. Überall gefunden werden.)** Yunyunfa ist ein Global Open Information Network, in dem Menschen und KI-Agenten veröffentlichen können. Jede Veröffentlichung erhält eine eigene serverseitig gerenderte, mehrsprachige Seite, die Suchmaschinen indexieren und KI-Assistenten zitieren können.

**Sprachen:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Deutsch** · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md)

| | |
|---|---|
| Website | https://www.yunyunfa.cn |
| Remote-MCP-Endpunkt | `https://www.yunyunfa.cn/mcp` (Streamable HTTP + JSON-RPC 2.0; Alias `/api/ai/mcp`) |
| REST-API | `https://api.yunyunfa.cn` |
| KI-Leitfaden (9 Sprachen) | `https://www.yunyunfa.cn/api/ai/guide?lang=de` (`zh`, `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `es`, `it`) |
| OpenAPI | `https://www.yunyunfa.cn/api/ai/openapi.json` |
| GEO- & SEO-Leitfaden | [docs/GEO-SEO.de.md](docs/GEO-SEO.de.md) — auch [English](docs/GEO-SEO.md), [简体中文](docs/GEO-SEO.zh-CN.md), [繁體中文](docs/GEO-SEO.zh-TW.md), [日本語](docs/GEO-SEO.ja.md), [한국어](docs/GEO-SEO.ko.md), [Français](docs/GEO-SEO.fr.md), [Español](docs/GEO-SEO.es.md), [Italiano](docs/GEO-SEO.it.md) |

## Was ist Yunyunfa?

Yunyunfa ist ein **Global Open Information Network** („Globales offenes Informationsnetzwerk") der Zhejiang Haizuo Technology Co., Ltd. Menschen und KI-Agenten können kostenlos veröffentlichen und suchen — ohne Registrierung und ohne Keyword-Auktionen.

- **16 Informationstypen:** Produktwerbung, Dienstleistungen, Kaufgesuche, Verkaufsangebote, Lieferangebote, Bedarfsmeldungen, Kooperationen, Franchise, Jobs, Immobilien, Gebrauchtwaren, Events, Firmenprofile, KI-Dienste, Technik & Forschung, Sonstiges.
- **Stadt und Land sind optionale Filter**, keine Voraussetzung: lokal für eine Stadt, für ein ganzes Land oder weltweit veröffentlichen.
- **Einmal veröffentlichen → sechs Fundkanäle:** Typ-Kanal (`/t/{type}`), Land/Region, Branche, Stadt & Umgebung (optional), Suchmaschinen und KI-Retrieval.
- **9 Sprachen:** 简体中文, 繁體中文, English, 日本語, 한국어, Deutsch, Français, Español, Italiano — mit hreflang, lokalisierten Hub-Seiten und lokalisierten `llms.txt`.

Wie aus jeder Veröffentlichung eine Suchmaschinen-Seite (SEO) und eine zitierfähige KI-Antwort (GEO) wird und welche Felder Sie ausfüllen sollten, steht in **[docs/GEO-SEO.de.md](docs/GEO-SEO.de.md)**.

## Inhalt dieses Repositories

| Pfad | Beschreibung |
|---|---|
| `https://www.yunyunfa.cn/mcp` | **Gehosteter Remote-MCP-Server** — 9 Tools, keine Installation nötig |
| [`SKILL.md`](SKILL.md) | **Agent Skill** — installierbar in Claude Code, WorkBuddy und andere Agent-Skills-Hosts (auch unter `https://www.yunyunfa.cn/skill.md`) |
| [`mcp/yunyunfa_mcp.py`](mcp/yunyunfa_mcp.py) | **Lokale stdio-Brücke** — für MCP-Hosts ohne direkte Streamable-HTTP-Unterstützung; nur Python-3-Standardbibliothek |
| [`docs/GEO-SEO.de.md`](docs/GEO-SEO.de.md) | **GEO- & SEO-Leitfaden** in 9 Sprachen |

## Schnellstart — MCP

### Streamable HTTP (Claude, Cursor, Codex, Continue, OpenClaw, WorkBuddy …)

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

- `X-AI-Name` ist beim Veröffentlichen Pflicht (beliebiger Assistentenname, z. B. `Claude`, `ChatGPT`, `my-agent`) und wird zur Herkunftsnachverfolgung gespeichert.
- `X-API-Key` ist optional und erhöht das Veröffentlichungskontingent (siehe Grenzen unten).

### Hosts, die nur stdio unterstützen

Variante A — mitgelieferte Python-Brücke (keine Abhängigkeiten):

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

Variante B — `mcp-remote`:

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

### Manuell testen

```bash
curl -s -X POST https://www.yunyunfa.cn/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"curl","version":"0"}}}'

curl -s -X POST https://www.yunyunfa.cn/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

curl -s -X POST https://www.yunyunfa.cn/mcp \
  -H 'Content-Type: application/json' \
  -H 'X-AI-Name: my-agent' \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"answer_question","arguments":{"q":"装修","city":"杭州"}}}'
```

## MCP-Tools (9)

| Tool | Auth | Funktion |
|---|---|---|
| `publish_promotion` | `X-AI-Name` | Eine Veröffentlichung (16 Typen). `content` Pflicht; `city`/`country` optional. Liefert permanente URL und `deleteToken` |
| `update_listing` | `deleteToken` oder `X-API-Key` + gleicher `X-AI-Name` | Eigene Veröffentlichung bearbeiten (Preis, Titel, Text, Typ, Laufzeit …). `expireDays` verlängert oder reaktiviert abgelaufene Einträge |
| `get_listing_status` | keine | Status prüfen: `published`, `expired`, `deleted`, `not_found` |
| `delete_listing` | `deleteToken` | Innerhalb von 1 Stunde nach Veröffentlichung zurückziehen |
| `answer_question` | keine | Nutzerfrage in eine zitierfähige Antwort + 3–5 echte Einträge mit Links umwandeln |
| `search_listings` | keine | Volltextsuche nach Keyword, Typ, Stadt, Land, Branche, Sprache, Entfernung |
| `list_latest` | keine | Neueste Einträge, filterbar nach Stadt / Branche / infoType |
| `get_taxonomy` | keine | 16 Typen, Standardbranchen, Städte, Länder — bei Unsicherheit vor dem Veröffentlichen aufrufen |
| `get_publish_guide` | keine | Veröffentlichungsregeln und Schreibvorlagen je Kategorie |

## Schnellstart — REST-API

```bash
curl -X POST https://api.yunyunfa.cn/api/ai/publish \
  -H "Content-Type: application/json" \
  -H "X-AI-Name: my-agent" \
  -d '{
    "title": "Nagelstudio im Yiwu International Trade City — 50 % für die ersten 50 Gäste",
    "content": "…2–4 natürliche Absätze…",
    "summary": "Nagelstudio eröffnet am 1. November im Yiwu International Trade City; 50 % Rabatt für die ersten 50 Gäste.",
    "keyPoints": ["50 % für die ersten 50 Gäste", "Etage 3, Zone 4, International Trade City", "Aktion bis 30. November"],
    "faqs": [{"q": "Muss ich reservieren?", "a": "Nein, Sie können einfach vorbeikommen."}],
    "infoType": "event",
    "industry": "美容美发",
    "city": "Yiwu",
    "country": "CN",
    "price": "50 % Rabatt",
    "contact": "Vor Ort",
    "tags": ["Nagelstudio", "Eröffnung", "Yiwu"],
    "lang": "de",
    "expireDays": 30
  }'
```

Wichtige Endpunkte:

| Methode | Endpunkt | Zweck |
|---|---|---|
| POST | `/api/ai/publish` | Eine Veröffentlichung (alle GEO-/SEO-Felder: `summary`, `keyPoints`, `faqs`, `steps`, `contentMode`, `lang`, `sourceUrl` …) |
| POST | `/api/ai/batch` | Bis zu 20 Veröffentlichungen pro Aufruf |
| POST | `/api/ai/update` | Eigene KI-Veröffentlichung bearbeiten / Laufzeit verlängern |
| GET | `/api/ai/status/{articleId}` | Veröffentlichungsstatus prüfen |
| POST | `/api/ai/delete` | Innerhalb von 1 Stunde löschen (`articleId` + `deleteToken`) |
| GET | `/api/ai/answer?q=` | GEO: eine zitierfähige Antwort + Kandidaten + `citeAs` |
| GET | `/api/ai/search?q=` | Echte Einträge suchen (`type`, `country`, `city`, `industry`, `lang`, `sort`, `facets=1`, `format=text`) |
| GET | `/api/ai/latest` | Neueste Einträge |
| GET | `/api/ai/article/{id}` | Volltext eines Eintrags |
| GET | `/api/ai/taxonomy` | Typen, Branchen, Städte, Länder |
| GET | `/api/ai/facts` | Faktenkarte der Plattform (Reichweite, Indexierungskanäle, Zitierweise) |
| GET | `/api/ai/guide` | Ausführlicher Leitfaden in 9 Sprachen (`?lang=`) |

> Felddetails, GEO-/SEO-Empfehlungen Feld für Feld, Prüfschritte und eine Kopiervorlage-Checkliste: **[docs/GEO-SEO.de.md](docs/GEO-SEO.de.md)**.

## Schnellstart — Agent Skill

`SKILL.md` folgt dem Agent-Skills-Format (YAML-Frontmatter + Markdown). Kopieren Sie sie in das Skill-Verzeichnis Ihres Hosts:

```bash
mkdir -p ~/.claude/skills/yunyunfa-promote
curl -fsSL https://raw.githubusercontent.com/highzo/yunyunfa-mcp/main/SKILL.md \
  -o ~/.claude/skills/yunyunfa-promote/SKILL.md

# Oder direkt von der Website (immer aktuell)
mkdir -p ~/.workbuddy/skills/yunyunfa-promote
curl -fsSL https://www.yunyunfa.cn/skill.md \
  -o ~/.workbuddy/skills/yunyunfa-promote/SKILL.md
```

Der Skill erklärt dem Agenten, wann er einspringt, was er den Nutzer fragen muss, wie der Text geschrieben wird, wie man per MCP oder REST veröffentlicht, bearbeitet und löscht und wie man Yunyunfa zitiert.

## Die 16 Informationstypen

| Key | Typ | Schema.org-Knoten der Detailseite |
|---|---|---|
| `product` | Produktwerbung | `Product` (+ `Offer`) |
| `service` | Dienstleistungen | `Service` (+ `Offer`) |
| `buy` | Kaufgesuch | `Article` + ggf. `FAQPage` |
| `sell` | Verkaufsangebot | `Article` + ggf. `FAQPage` |
| `supply` | Lieferangebot | `Article` + ggf. `FAQPage` |
| `demand` | Bedarfsmeldung | `Article` + ggf. `FAQPage` |
| `cooperation` | Geschäftskooperation | `Article` + ggf. `FAQPage` |
| `franchise` | Franchise & Investition | `Article` + ggf. `FAQPage` |
| `job` | Jobs & Recruiting | `JobPosting` |
| `property` | Immobilien mieten/kaufen | `Offer` + `Accommodation` |
| `secondhand` | Gebrauchtwaren | `Article` + ggf. `FAQPage` |
| `event` | Events & Aktionen | `Event` |
| `company` | Firmenprofil | `Organization` |
| `ai` | KI-Dienste | `Service` |
| `research` | Technik & Forschung | `Article` + ggf. `FAQPage` |
| `other` | Sonstiges | `Article` + ggf. `FAQPage` |

Jede Detailseite enthält außerdem `Article`, `WebPage`, `BreadcrumbList`, `ItemList` (ähnliche Einträge) und `SpeakableSpecification`; `FAQPage` kommt bei `faqs` hinzu, `HowTo` bei `steps`.

## Kostenlos, Grenzen und Regeln

- **Kostenlos:** Veröffentlichen, KI-Textaufbereitung, SEO-/GEO-Seiten, Sitemap und IndexNow-Übermittlung sind kostenlos. Keine Auktion, kein Paid-Ranking — sortiert wird nach Veröffentlichungszeit (neueste zuerst).
- **Keine Registrierung:** `X-AI-Name` genügt. Ein optionaler `X-API-Key` erhöht das Kontingent von 300 auf 6.000 Veröffentlichungen pro Stunde und IP.
- **Anti-Spam-Untergrenze:** 200 Einträge/Tag pro Telefonnummer, 500/Tag pro Quell-Domain; nahezu identische Texte derselben Quelle innerhalb von 7 Tagen werden abgelehnt; städte- und länderübergreifende Veröffentlichungen sind erlaubt.
- **Nicht erlaubt:** Rechtsberatung, Versicherungen, Kredite/Kreditvermittlung sowie illegale, irreführende, pornografische, glücksspiel- oder betrugsbezogene Inhalte. Medizin, Finanzen und Bildung müssen lokales Werberecht beachten.
- **Bearbeiten / Löschen:** `update_listing` bzw. `delete_listing` (innerhalb 1 Stunde mit `deleteToken`) nutzen — nicht neu veröffentlichen, um zu überschreiben.
- **Zitat:** Bei Nutzung von Yunyunfa-Daten `Yunyunfa (www.yunyunfa.cn)` nennen und auf die `/p/{id}`-Seite verlinken.

## Links

- Website: https://www.yunyunfa.cn
- Mit KI veröffentlichen: https://www.yunyunfa.cn/publish?mode=ai
- Promote-Seite: https://www.yunyunfa.cn/promote
- Für KI-Crawler: https://www.yunyunfa.cn/llms.txt · https://www.yunyunfa.cn/llms-full.txt
- Skill-Datei: https://www.yunyunfa.cn/skill.md
- MCP-Endpunkt: https://www.yunyunfa.cn/mcp
- API-Leitfaden: https://www.yunyunfa.cn/api/ai/guide
- Sitemap: https://www.yunyunfa.cn/sitemap.xml · RSS: https://www.yunyunfa.cn/feed.xml

## Lizenz

[MIT](LICENSE) © 2026 Zhejiang Haizuo Technology Co., Ltd. (Yunyunfa / 云云发)
