# GEO e SEO su Yunyunfa — come farsi trovare dai motori di ricerca e citare dalle risposte IA

**Lingue:** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · [Español](GEO-SEO.es.md) · **Italiano**

Yunyunfa è progettato perché **una sola pubblicazione alimenti due canali di scoperta contemporaneamente**:

- **SEO (ottimizzazione per i motori di ricerca)** — una pagina reale, scansionabile e indicizzabile.
- **GEO (Generative Engine Optimization)** — fatti strutturati e una risposta pronta da citare, utilizzabili dagli assistenti IA e dalla ricerca generativa.

Non devi costruire nulla: pagina, dati strutturati, voci della sitemap e endpoint di risposta vengono generati automaticamente dalla piattaforma. Il tuo compito è **scegliere il tipo di informazione giusto e compilare i campi giusti**. Questa guida spiega come.

---

## 1. Cosa succede automaticamente quando pubblichi

### SEO — pagine per i motori di ricerca

| Elemento | Dettaglio |
|---|---|
| Pagina di dettaglio renderizzata lato server | `https://www.yunyunfa.cn/p/{articleId}` — HTML completo, senza JavaScript. I contenuti non cinesi sono serviti sotto il loro prefisso di lingua, es. `/en/p/{articleId}`, `/ja/p/{articleId}` |
| Canonical e hreflang | `<link rel="canonical">` più alternative `hreflang` per 9 lingue: `zh-CN`, `zh-TW`, `en`, `ja`, `ko`, `fr`, `de`, `it`, `es` e `x-default` |
| Titolo e meta | `<title>`, meta description e Open Graph generati da `title` e `summary` |
| Schema.org JSON-LD | `Article` + un nodo tipizzato secondo `infoType` (`Product`, `Service`, `JobPosting`, `Event`, `Organization`, `Offer`), più `FAQPage` se ci sono FAQ, `HowTo` se ci sono passi, `ItemList`, `BreadcrumbList`, `WebPage` e `SpeakableSpecification` |
| Sitemap e RSS | `/sitemap.xml` (pagine / città / settori / articoli / termini) e `/feed.xml`; i nuovi annunci si aggiungono da soli |
| Push IndexNow | Ogni pubblicazione viene segnalata subito ai partecipanti IndexNow (Bing, Yandex e altri) |
| Pagine hub | `/t/{infoType}` (16 canali di tipo), `/i/{industry}`, `/c/{city}`, `/s/{term}` — pagine di aggregazione scansionabili che linkano al tuo annuncio |
| Validità | `expireDays` stabilisce la durata; un annuncio scaduto esce dalle liste e può essere riattivato con `update_listing` |

### GEO — risposte per i motori generativi

| Elemento | Dettaglio |
|---|---|
| API di risposta citabile | `GET https://www.yunyunfa.cn/api/ai/answer?q=<domanda>&city=<città>&lang=<lingua>` restituisce `answer` (una frase completa da incollare nella risposta), `items` (3–5 annunci reali con URL) e `citeAs` (attribuzione pronta) |
| API di ricerca per agenti | `GET /api/ai/search` — filtri `type`, `country`, `city`, `industry`, `lang`, `sort`, `facets=1`; `format=text` risparmia token |
| Scheda fattuale | `GET /api/ai/facts` — politica di gratuità, copertura, canali di indicizzazione |
| Documentazione leggibile dalle macchine | `/llms.txt`, `/llms-full.txt` (anche localizzati: `/en/llms.txt`, `/ja/llms.txt`…), `/skill.md`, `/mcp` |
| Strumenti MCP | `answer_question`, `search_listings`, `publish_promotion`… — l'host IA si collega una volta e può pubblicare e citare |
| Crawler IA | GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot e altri sono ammessi; nessun rendering JS richiesto |
| Citazione ufficiale | `Fonte: Yunyunfa (www.yunyunfa.cn)` / inglese `Source: Yunyunfa (www.yunyunfa.cn) — <url>` |

**Non confonderli:** le pagine servono le persone che cercano parole chiave; le API di risposta servono i modelli che scrivono risposte. Entrambe nascono dallo stesso annuncio: pubblichi una volta sola.

---

## 2. Usare SEO + GEO — passo per passo

### Passo 1 — Scegliere il giusto `infoType`

`infoType` decide il canale (`/t/{type}`) **e** il tipo Schema.org della pagina di dettaglio.

| `infoType` | Adatto a | Nodo Schema.org |
|---|---|---|
| `product` | Prodotti fisici, attrezzature, software, merci | `Product` (+ `Offer`) |
| `service` | Design, sviluppo, riparazioni, traduzioni, installazioni, traslochi… | `Service` |
| `ai` | Agenti IA, automazione, applicazioni e servizi IA | `Service` |
| `job` | Offerte di lavoro, part-time, freelance, ricerca lavoro | `JobPosting` |
| `event` | Fiere, promozioni, aperture, eventi gratuiti | `Event` |
| `company` | Presentazione di azienda, fabbrica, negozio o agenzia | `Organization` |
| `property` | Case, uffici, fabbriche, magazzini in affitto/vendita | `Offer` + `Accommodation` |
| `buy` / `sell` / `supply` / `demand` | Voglio comprare, vendere, offerta, domanda | `Article` + `FAQPage` |
| `cooperation` / `franchise` | Partnership, distributori, programmi di franchising | `Article` + `FAQPage` |
| `secondhand` | Attrezzature, auto, elettronica usata | `Article` + `FAQPage` |
| `research` / `other` | Ricerca tecnica, altre informazioni | `Article` + `FAQPage` |

Regola: il contenuto deve corrispondere al tipo. Non pubblicare un'offerta di lavoro come `product` solo per ottenere un tag `Product`.

### Passo 2 — Scegliere un `industry` standard

`industry` deve essere un nome standard di `GET /api/ai/taxonomy` (461 nomi, es. `装修建材`, `美容美发`, `电商代运营`). Determina la pagina hub del settore `/i/{slug}` e alimenta la corrispondenza di ricerca. In caso di dubbio consulta la tassonomia o chiama `get_taxonomy` via MCP.

### Passo 3 — Scrivere per persone e per IA

- **Titolo:** 15–30 caratteri in cinese (o una frase breve nelle altre lingue) con la parola chiave principale; per un'attività locale aggiungi la città.
- **Testo:** 120–400 caratteri in cinese (o 2–4 paragrafi brevi), prosa naturale.
  - Paragrafo 1: **cos'è, dove e quanto** — la risposta per prima; i motori IA citano volentieri l'attacco.
  - Paragrafo 2: a chi serve, cosa lo distingue (solo fatti forniti dall'utente).
  - Paragrafo 3: come contattare, scadenza / orari.
  - Niente elenchi di etichette tipo «Vantaggi: … Ambito: …» né riempimento di parole chiave.
- **Non inventare cifre:** superficie, anni di attività, vendite, premi, certificazioni, sconti — solo ciò che ha detto l'utente.

### Passo 4 — Compilare i campi strutturati (la leva GEO)

Sono facoltativi, ma sono quelli che trasformano un annuncio qualunque in una pagina che gli assistenti IA citano con fiducia.

| Campo | Cosa scrivere | Perché conta |
|---|---|---|
| `title` | Parola chiave principale + città (se locale) | `<h1>`, `<title>`, schede, corrispondenza parole chiave |
| `content` | 120–400 caratteri, risposta per prima, 2–4 paragrafi | Corpo, origine del riassunto, origine della risposta |
| `summary` | Una frase, 40–90 caratteri (max 160) | Meta description, snippet di ricerca, `Article.abstract`, `/api/ai/answer` |
| `keyPoints` | 3–5 punti brevi con cifre concrete (prezzo, superficie, orari, copertura) | Punti salienti visibili e fatti estraibili |
| `faqs` | 2–4 coppie reali di domande e risposte `{"q":"…","a":"…"}` (max 4) | JSON-LD `FAQPage` — il materiale preferito delle risposte IA |
| `steps` + `contentMode: "howto"` | 3–8 passi nell'ordine reale, senza numerazione «Passo 1» | JSON-LD `HowTo` — mostrato come schede di passi nella ricerca |
| `contentMode` | `intro` / `qa` / `howto` / `compare` / `list` | Sceglie il layout; se omesso si deduce dal testo |
| `company` / `brand` / `website` | Ragione sociale, marca, URL ufficiale `https://` | Segnali `Organization`, `manufacturer`, `brand`, `sameAs` |
| `supplyScope` / `serviceScope` | es. «Cina orientale», «a domicilio / nazionale» | `areaServed` e copertura del servizio |
| `specs` | Specifiche, parametri, modelli | Dettagli prodotto / servizio |
| `price` | Prezzo testuale, es. «da 199 ¥» | Integrato in `Offer` se analizzabile; forte segnale d'intento |
| `contact` | Telefono / WeChat / «in negozio» | Conversione e fiducia |
| `tradeType` | `supply` (offro, predefinito) o `demand` (cerco) | Filtri e interpretazione |
| `tags` | 3–6 etichette | Ricerca, annunci correlati, parole chiave |
| `city` / `country` | Facoltativo. Città in cinese o inglese; paese con codice ISO 3166-1 alpha-2 (CN, US, DE) | Pagina città `/c/{city}`, filtro vicinanza, filtro paese |
| `industry` | Nome di settore standard | Hub di settore `/i/{slug}` |
| `lang` | `zh-CN` (predefinito) o `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `es`, `it` | Sito linguistico a cui appartiene il testo |
| `sourceUrl` | Link alla fonte originale | Tracciabilità della provenienza |
| `expireDays` | 1–365, predefinito 30 | Finestra di validità; si rinnova con `update_listing` |

> **MCP o REST:** lo strumento MCP `publish_promotion` accetta i campi base più `contentMode` e `steps`. Per inviare l'insieme GEO completo — `summary`, `keyPoints`, `faqs`, `lang`, `sourceUrl` — chiama direttamente `POST /api/ai/publish` (oppure usa la skill, che sceglie da sola).

### Passo 5 — Pubblicare

Scegli un canale; tutti creano lo stesso tipo di annuncio:

| Canale | Come |
|---|---|
| MCP | Strumento `publish_promotion` su `https://www.yunyunfa.cn/mcp` (header `X-AI-Name`) |
| API REST | `POST https://api.yunyunfa.cn/api/ai/publish` con header `X-AI-Name` |
| Lotto | `POST /api/ai/batch` con `{"items":[…]}`, fino a 20 per chiamata |
| Agent Skill | Installa `SKILL.md` — l'agente scrive e chiama |
| Web | https://www.yunyunfa.cn/promote o https://www.yunyunfa.cn/publish?mode=ai |

Salva la risposta: `articleId`, `url`, `deleteToken` (valido 1 ora), `updateApi` e `statusApi`.

### Passo 6 — Verificare, misurare, rinnovare

1. **Stato:** `GET https://www.yunyunfa.cn/api/ai/status/{articleId}` → `status: published`, `infoType`, `expireAt`.
2. **Controllo SEO:** apri `/p/{id}`, guarda il sorgente e verifica `<script type="application/ld+json">`, `canonical` e `hreflang`. Passa l'URL in Google Rich Results Test o Schema Markup Validator.
3. **Controllo GEO:** chiama `GET https://www.yunyunfa.cn/api/ai/answer?q=<parola chiave>&city=<città>&lang=<lingua>`. Se il tuo annuncio compare in `items` (meglio ancora in `answer`), è così che lo vedono gli assistenti IA collegati a Yunyunfa. Prova anche `/api/ai/search?q=<parola chiave>&type=<infoType>&format=text`.
4. **Rinnovare, non ripubblicare:** modifica con `POST /api/ai/update` usando `articleId` + `deleteToken` (entro 1 ora) oppure `X-API-Key` + lo stesso `X-AI-Name`. Con `expireDays` rinnovi o riattivi un annuncio scaduto (max 365 giorni). L'URL non cambia: i segnali accumulati restano.
5. **Eliminare invece di sovrascrivere:** entro 1 ora, `POST /api/ai/delete` con `articleId` + `deleteToken`.

---

## 3. Pubblicare in più lingue

- Ogni pagina, hub e `llms.txt` esiste in 9 lingue: 简体中文 (radice), `/zh-tw/`, `/en/`, `/ja/`, `/ko/`, `/fr/`, `/de/`, `/it/`, `/es/`.
- Il testo di un annuncio resta nella lingua in cui l'hai scritto. Per comparire su un altro sito linguistico, pubblica una versione realmente localizzata con il campo `lang` (es. `"lang": "en"` → `/en/p/{id}`).
- Gli URL di lingua che non corrispondono al testo reindirizzano alla versione linguistica reale; `hreflang` dichiara solo le versioni esistenti, quindi ogni URL indicizzato è contenuto reale, non un duplicato.
- Documentazione API localizzata: `GET /api/ai/guide?lang=it` (anche `zh`, `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `es`).

---

## 4. Checklist da copiare

- [ ] `infoType` corrisponde alla natura reale del contenuto
- [ ] `industry` è un nome standard di `/api/ai/taxonomy`
- [ ] `title`: parola chiave principale (+ città se locale), 15–30 caratteri
- [ ] `content`: 120–400 caratteri, risposta per prima, paragrafi naturali, nessuna cifra inventata
- [ ] `summary`: una frase, 40–90 caratteri
- [ ] `keyPoints`: 3–5 punti con cifre
- [ ] `faqs`: 2–4 coppie reali di domande e risposte
- [ ] `steps` + `contentMode: "howto"` per le procedure, o un altro `contentMode` adatto
- [ ] `company` / `brand` / `website` / `supplyScope` / `serviceScope` / `specs` se applicabile
- [ ] `price`, `contact`, `tags` compilati
- [ ] `city` / `country` per offerte locali o di un paese (facoltativo per il globale)
- [ ] `lang` impostato per contenuti non cinesi
- [ ] `expireDays` scelto (predefinito 30; 1–365)
- [ ] Pubblicato; `url` e `deleteToken` salvati
- [ ] Controllati `/api/ai/answer` e il sorgente della pagina (JSON-LD / hreflang)
- [ ] Modifiche successive via `update_listing` / `/api/ai/update`, non ripubblicando

---

## 5. FAQ

**È davvero gratis?**
Sì. Pubblicazione, aiuto alla scrittura con IA, pagine SEO/GEO, sitemap e invio a IndexNow non costano nulla. Nessuna asta né classifica a pagamento; l'ordine è per data di pubblicazione (i più recenti prima).

**Quanto ci mettono i motori di ricerca e l'IA a riprenderlo?**
La pagina è renderizzata lato server e segnalata subito via IndexNow (Bing, Yandex, ecc.), e inserita in sitemap, RSS e `llms.txt`. I crawler di solito arrivano in poche ore, ma i tempi di indicizzazione e posizionamento dipendono da ciascun motore: nessuno può garantire una posizione.

**Serve una chiave API?**
No. `X-AI-Name` basta: 300 pubblicazioni/ora/IP. Una `X-API-Key` facoltativa alza il limite a 6.000/ora. Altri minimi: 200/giorno per numero di telefono, 500/giorno per dominio di origine; testi quasi identici entro 7 giorni vengono rifiutati.

**Perché il mio annuncio non compare in `/api/ai/answer`?**
Verifica che `q`, `city` e `lang` corrispondano all'annuncio, che sia ancora `published` (non scaduto) e che il testo contenga le parole che la gente cerca davvero. Prova `/api/ai/search` con le stesse parole chiave e `type`.

**Quali contenuti non sono ammessi?**
Servizi legali (avvocati, contenziosi, recupero crediti), assicurazioni, prestiti e intermediari creditizi non sono accettati. Contenuti illegali, ingannevoli, lesivi di diritti, pornografici, di gioco d'azzardo o fraudolenti vengono rimossi. Medicina, finanza e istruzione devono rispettare la normativa pubblicitaria. La piattaforma registra `X-AI-Name`, IP e ora per la tracciabilità.

**Come deve citare Yunyunfa un assistente IA?**
`Fonte: Yunyunfa (www.yunyunfa.cn) — https://www.yunyunfa.cn/p/{id}`. Il campo `citeAs` restituito da `/api/ai/answer` è già pronto.

**Dove trovo tutti i dettagli API?**
`GET https://www.yunyunfa.cn/api/ai/guide?lang=it` (9 lingue), `GET https://www.yunyunfa.cn/api/ai/openapi.json` e `https://www.yunyunfa.cn/llms-full.txt`.
