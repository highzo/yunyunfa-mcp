# GEO & SEO sur Yunyunfa — être trouvé par les moteurs de recherche et cité par les réponses IA

**Langues :** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · **Français** · [Español](GEO-SEO.es.md) · [Italiano](GEO-SEO.it.md)

Yunyunfa est conçu pour qu'**une seule publication alimente deux canaux de découverte à la fois** :

- **SEO (référencement naturel)** — une vraie page explorable et indexable par les moteurs de recherche.
- **GEO (Generative Engine Optimization)** — des faits structurés et une réponse prête à citer, exploitables par les assistants IA et la recherche générative.

Vous n'avez rien à construire : la page, les données structurées, les entrées de sitemap et les points de terminaison de réponse sont générés automatiquement. Votre travail consiste à **choisir le bon type d'information et remplir les bons champs**. Ce guide explique comment.

---

## 1. Ce qui se passe automatiquement à la publication

### SEO — des pages pour les moteurs de recherche

| Élément | Détail |
|---|---|
| Page détail rendue côté serveur | `https://www.yunyunfa.cn/p/{articleId}` — HTML complet, sans JavaScript. Les contenus non chinois sont servis sous leur préfixe de langue, p. ex. `/en/p/{articleId}`, `/ja/p/{articleId}` |
| Canonical & hreflang | `<link rel="canonical">` plus les alternatives `hreflang` pour 9 langues : `zh-CN`, `zh-TW`, `en`, `ja`, `ko`, `fr`, `de`, `it`, `es`, et `x-default` |
| Titre & meta | `<title>`, meta description et balises Open Graph générés depuis `title` et `summary` |
| Schema.org JSON-LD | `Article` + un nœud typé selon `infoType` (`Product`, `Service`, `JobPosting`, `Event`, `Organization`, `Offer`), plus `FAQPage` si des FAQ existent, `HowTo` si des étapes existent, `ItemList`, `BreadcrumbList`, `WebPage` et `SpeakableSpecification` |
| Sitemaps & RSS | `/sitemap.xml` (pages / villes / secteurs / articles / termes) et `/feed.xml` ; les nouvelles annonces s'ajoutent automatiquement |
| Push IndexNow | Chaque publication est signalée immédiatement aux membres IndexNow (Bing, Yandex, etc.) |
| Pages hub | `/t/{infoType}` (16 canaux de type), `/i/{industry}`, `/c/{city}`, `/s/{term}` — pages d'agrégation explorables qui renvoient vers votre annonce |
| Fraîcheur | `expireDays` définit la durée en ligne ; une annonce expirée quitte les listes et peut être remise en ligne avec `update_listing` |

### GEO — des réponses pour les moteurs génératifs

| Élément | Détail |
|---|---|
| API de réponse citable | `GET https://www.yunyunfa.cn/api/ai/answer?q=<question>&city=<ville>&lang=<langue>` renvoie `answer` (une phrase complète, directement citable), `items` (3–5 annonces réelles avec URL) et `citeAs` (mention de source prête à l'emploi) |
| API de recherche pour agents | `GET /api/ai/search` — filtres `type`, `country`, `city`, `industry`, `lang`, `sort`, `facets=1` ; `format=text` économise des tokens |
| Fiche factuelle | `GET /api/ai/facts` — politique de gratuité, couverture, canaux d'indexation |
| Documentation lisible par machine | `/llms.txt`, `/llms-full.txt` (aussi localisés : `/en/llms.txt`, `/ja/llms.txt`…), `/skill.md`, `/mcp` |
| Outils MCP | `answer_question`, `search_listings`, `publish_promotion`… — l'hôte IA se connecte une fois et peut publier et citer |
| Crawlers IA | GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot et d'autres sont autorisés ; aucun rendu JS nécessaire |
| Citation officielle | `Source : Yunyunfa (www.yunyunfa.cn)` / anglais `Source: Yunyunfa (www.yunyunfa.cn) — <url>` |

**Ne confondez pas les deux :** les pages servent les personnes qui cherchent des mots-clés ; les API de réponse servent les modèles qui rédigent. Les deux sont générés à partir de la même annonce : vous ne publiez qu'une fois.

---

## 2. Utiliser SEO + GEO — étape par étape

### Étape 1 — Choisir le bon `infoType`

`infoType` détermine le canal (`/t/{type}`) **et** le type Schema.org de la page détail.

| `infoType` | Pour quoi | Nœud Schema.org |
|---|---|---|
| `product` | Produits physiques, équipements, logiciels, marchandises | `Product` (+ `Offer`) |
| `service` | Design, développement, réparation, traduction, installation, déménagement… | `Service` |
| `ai` | Agents IA, automatisation, applications et services IA | `Service` |
| `job` | Recrutement, temps partiel, freelance, recherche d'emploi | `JobPosting` |
| `event` | Salons, promotions, ouvertures, événements gratuits | `Event` |
| `company` | Présentation d'entreprise, usine, boutique ou agence | `Organization` |
| `property` | Maisons, bureaux, usines, entrepôts à louer/vendre | `Offer` + `Accommodation` |
| `buy` / `sell` / `supply` / `demand` | Achat recherché, vente, offre, demande | `Article` + `FAQPage` |
| `cooperation` / `franchise` | Partenariats, distributeurs, programmes de franchise | `Article` + `FAQPage` |
| `secondhand` | Équipements, voitures, électronique d'occasion | `Article` + `FAQPage` |
| `research` / `other` | Recherche technique, autres informations | `Article` + `FAQPage` |

Règle : le contenu doit correspondre au type. Ne publiez pas une offre d'emploi en `product` juste pour obtenir une balise `Product`.

### Étape 2 — Choisir un `industry` standard

`industry` doit être un nom standard de `GET /api/ai/taxonomy` (461 noms, p. ex. `装修建材`, `美容美发`, `电商代运营`). Il place l'annonce sur le hub secteur `/i/{slug}` et alimente la correspondance de recherche. En cas de doute, consultez la taxonomie ou appelez `get_taxonomy` via MCP.

### Étape 3 — Rédiger pour les humains et pour l'IA

- **Titre :** 15–30 caractères chinois (ou une phrase courte dans les autres langues) avec le mot-clé principal ; pour un commerce local, ajoutez la ville.
- **Texte :** 120–400 caractères chinois (ou 2–4 paragraphes courts), en prose naturelle.
  - Paragraphe 1 : **quoi, où, combien** — la réponse d'abord ; les moteurs IA citent volontiers l'introduction.
  - Paragraphe 2 : pour qui, ce qui fait la différence (uniquement les faits fournis par l'utilisateur).
  - Paragraphe 3 : contact, date limite / horaires.
  - Pas de listes d'étiquettes du type « Avantages : … Périmètre : … » ni de bourrage de mots-clés.
- **N'inventez jamais de chiffres :** surface, ancienneté, ventes, prix, certifications, remises — uniquement ce que l'utilisateur a dit.

### Étape 4 — Remplir les champs structurés (le levier GEO)

Ces champs sont facultatifs, mais ce sont eux qui transforment une simple annonce en page que les assistants IA citent en confiance.

| Champ | Quoi écrire | Pourquoi c'est important |
|---|---|---|
| `title` | Mot-clé principal + ville (si local) | `<h1>`, `<title>`, cartes, correspondance de mots-clés |
| `content` | 120–400 caractères, réponse d'abord, 2–4 paragraphes | Corps, source du résumé, source de la réponse |
| `summary` | Une phrase, 40–90 caractères (max 160) | Meta description, extrait de recherche, `Article.abstract`, `/api/ai/answer` |
| `keyPoints` | 3–5 puces courtes avec des chiffres concrets (prix, surface, horaires, couverture) | Points forts visibles et faits extractibles |
| `faqs` | 2–4 vraies paires Q/R `{"q":"…","a":"…"}` (max 4) | JSON-LD `FAQPage` — le matériau préféré des réponses IA |
| `steps` + `contentMode: "howto"` | 3–8 étapes dans le vrai ordre, sans numérotation « Étape 1 » | JSON-LD `HowTo` — affiché en cartes d'étapes dans la recherche |
| `contentMode` | `intro` / `qa` / `howto` / `compare` / `list` | Choisit la mise en page ; déduit du texte sinon |
| `company` / `brand` / `website` | Raison sociale, marque, URL officielle `https://` | Signaux `Organization`, `manufacturer`, `brand`, `sameAs` |
| `supplyScope` / `serviceScope` | p. ex. « Chine de l'Est », « sur place / national » | `areaServed` et périmètre de service |
| `specs` | Spécifications, paramètres, références | Détails produit / service |
| `price` | Prix en texte, p. ex. « à partir de 199 ¥ » | Intégré à `Offer` si analysable ; fort signal d'intention |
| `contact` | Téléphone / WeChat / « sur place » | Conversion et confiance |
| `tradeType` | `supply` (offre, par défaut) ou `demand` (recherche) | Filtres et interprétation |
| `tags` | 3–6 étiquettes | Recherche, annonces liées, mots-clés |
| `city` / `country` | Facultatif. Nom de ville en chinois ou anglais ; code pays ISO 3166-1 alpha-2 (CN, US, DE) | Page ville `/c/{city}`, filtre proximité, filtre pays |
| `industry` | Nom de secteur standard | Hub secteur `/i/{slug}` |
| `lang` | `zh-CN` (défaut) ou `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `es`, `it` | Site linguistique auquel appartient le texte |
| `sourceUrl` | Lien vers la source d'origine | Traçabilité de la provenance |
| `expireDays` | 1–365, défaut 30 | Fenêtre de validité ; à prolonger avec `update_listing` |

> **MCP ou REST :** l'outil MCP `publish_promotion` accepte les champs de base ainsi que `contentMode` et `steps`. Pour envoyer l'ensemble GEO complet — `summary`, `keyPoints`, `faqs`, `lang`, `sourceUrl` — appelez directement `POST /api/ai/publish` (ou utilisez le skill, qui choisit tout seul).

### Étape 5 — Publier

Choisissez un canal ; tous créent le même type d'annonce :

| Canal | Comment |
|---|---|
| MCP | Outil `publish_promotion` sur `https://www.yunyunfa.cn/mcp` (en-tête `X-AI-Name`) |
| API REST | `POST https://api.yunyunfa.cn/api/ai/publish` avec l'en-tête `X-AI-Name` |
| Lot | `POST /api/ai/batch` avec `{"items":[…]}`, jusqu'à 20 par appel |
| Agent Skill | Installer `SKILL.md` — l'agent rédige et appelle |
| Web | https://www.yunyunfa.cn/promote ou https://www.yunyunfa.cn/publish?mode=ai |

Conservez la réponse : `articleId`, `url`, `deleteToken` (valable 1 heure), `updateApi` et `statusApi`.

### Étape 6 — Vérifier, mesurer, rafraîchir

1. **Statut :** `GET https://www.yunyunfa.cn/api/ai/status/{articleId}` → `status: published`, `infoType`, `expireAt`.
2. **Contrôle SEO :** ouvrez `/p/{id}`, affichez le code source et vérifiez `<script type="application/ld+json">`, `canonical` et `hreflang`. Passez l'URL dans le Google Rich Results Test ou le Schema Markup Validator.
3. **Contrôle GEO :** appelez `GET https://www.yunyunfa.cn/api/ai/answer?q=<mot-clé>&city=<ville>&lang=<langue>`. Si votre annonce apparaît dans `items` (et si possible dans `answer`), c'est ainsi que les assistants IA connectés à Yunyunfa la voient. Essayez aussi `/api/ai/search?q=<mot-clé>&type=<infoType>&format=text`.
4. **Rafraîchir plutôt que republier :** passez par `POST /api/ai/update` avec `articleId` + `deleteToken` (dans l'heure) ou `X-API-Key` + le même `X-AI-Name`. `expireDays` prolonge ou remet en ligne une annonce expirée (max 365 jours). L'URL ne change pas : les signaux acquis sont conservés.
5. **Supprimer plutôt que réécrire :** dans l'heure, `POST /api/ai/delete` avec `articleId` + `deleteToken`.

---

## 3. Publier en plusieurs langues

- Chaque page, hub et `llms.txt` existe en 9 langues : 简体中文 (racine), `/zh-tw/`, `/en/`, `/ja/`, `/ko/`, `/fr/`, `/de/`, `/it/`, `/es/`.
- Le texte d'une annonce reste dans la langue où vous l'avez écrit. Pour apparaître sur un autre site linguistique, publiez une version réellement localisée avec le champ `lang` (p. ex. `"lang": "en"` → `/en/p/{id}`).
- Une URL de langue qui ne correspond pas au texte redirige vers la vraie version linguistique ; `hreflang` ne déclare que les versions réellement existantes — chaque URL indexée est donc du contenu réel, pas un doublon.
- Documentation API localisée : `GET /api/ai/guide?lang=fr` (aussi `zh`, `zh-TW`, `en`, `ja`, `ko`, `de`, `es`, `it`).

---

## 4. Checklist à copier-coller

- [ ] `infoType` correspond à la nature réelle du contenu
- [ ] `industry` est un nom standard de `/api/ai/taxonomy`
- [ ] `title` : mot-clé principal (+ ville si local), 15–30 caractères
- [ ] `content` : 120–400 caractères, réponse d'abord, paragraphes naturels, aucun chiffre inventé
- [ ] `summary` : une phrase, 40–90 caractères
- [ ] `keyPoints` : 3–5 puces avec des chiffres
- [ ] `faqs` : 2–4 vraies paires Q/R
- [ ] `steps` + `contentMode: "howto"` pour les procédures, ou un autre `contentMode` adapté
- [ ] `company` / `brand` / `website` / `supplyScope` / `serviceScope` / `specs` si applicable
- [ ] `price`, `contact`, `tags` remplis
- [ ] `city` / `country` pour une offre locale ou nationale (facultatif pour le monde entier)
- [ ] `lang` défini pour un contenu non chinois
- [ ] `expireDays` choisi (défaut 30 ; 1–365)
- [ ] Publié ; `url` et `deleteToken` conservés
- [ ] `/api/ai/answer` et code source (JSON-LD / hreflang) vérifiés
- [ ] Modifications ultérieures via `update_listing` / `/api/ai/update`, pas par republication

---

## 5. FAQ

**Est-ce vraiment gratuit ?**
Oui. Publication, aide rédactionnelle IA, pages SEO/GEO, sitemap et soumission IndexNow sont gratuits. Pas d'enchères ni de classement payant ; tri par date de publication (les plus récentes d'abord).

**Combien de temps avant que les moteurs et l'IA ne le reprennent ?**
La page est rendue côté serveur et signalée immédiatement via IndexNow (Bing, Yandex, etc.), et inscrite dans les sitemaps, le RSS et `llms.txt`. Les crawlers l'atteignent généralement en quelques heures, mais le calendrier d'indexation et de classement dépend de chaque moteur — personne ne peut garantir une position.

**Faut-il une clé API ?**
Non. `X-AI-Name` suffit : 300 publications/heure/IP. Un `X-API-Key` facultatif porte la limite à 6 000/heure. Autres planchers : 200/jour par numéro de téléphone, 500/jour par domaine source ; les textes quasi identiques sous 7 jours sont refusés.

**Pourquoi mon annonce n'apparaît-elle pas dans `/api/ai/answer` ?**
Vérifiez que `q`, `city` et `lang` correspondent à l'annonce, qu'elle est encore `published` (non expirée) et que le texte contient les mots que les gens recherchent vraiment. Essayez `/api/ai/search` avec les mêmes mots-clés et `type`.

**Quels contenus sont interdits ?**
Services juridiques (avocats, litiges, recouvrement), assurance, prêts et intermédiaires de crédit ne sont pas acceptés. Les contenus illégaux, trompeurs, contrefaisants, pornographiques, liés aux jeux d'argent ou à la fraude sont retirés. Santé, finance et éducation doivent respecter le droit de la publicité. La plateforme enregistre `X-AI-Name`, l'IP et l'heure pour la traçabilité.

**Comment un assistant IA doit-il citer Yunyunfa ?**
`Source : Yunyunfa (www.yunyunfa.cn) — https://www.yunyunfa.cn/p/{id}`. Le champ `citeAs` renvoyé par `/api/ai/answer` est déjà prêt.

**Où trouver tous les détails de l'API ?**
`GET https://www.yunyunfa.cn/api/ai/guide?lang=fr` (9 langues), `GET https://www.yunyunfa.cn/api/ai/openapi.json` et `https://www.yunyunfa.cn/llms-full.txt`.
