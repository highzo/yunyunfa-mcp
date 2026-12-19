# GEO y SEO en Yunyunfa — cómo conseguir que te encuentren los buscadores y te citen las respuestas de IA

**Idiomas:** [English](GEO-SEO.md) · [简体中文](GEO-SEO.zh-CN.md) · [繁體中文](GEO-SEO.zh-TW.md) · [日本語](GEO-SEO.ja.md) · [한국어](GEO-SEO.ko.md) · [Deutsch](GEO-SEO.de.md) · [Français](GEO-SEO.fr.md) · **Español** · [Italiano](GEO-SEO.it.md)

Yunyunfa está diseñado para que **una sola publicación alimente dos canales de descubrimiento a la vez**:

- **SEO (optimización para buscadores)** — una página real, rastreable e indexable por los buscadores.
- **GEO (Generative Engine Optimization)** — hechos estructurados y una respuesta lista para citar, que los asistentes de IA y la búsqueda generativa pueden usar.

No tienes que construir nada: la página, los datos estructurados, las entradas del sitemap y los endpoints de respuesta los genera la plataforma automáticamente. Tu tarea es **elegir bien el tipo de información y rellenar los campos correctos**. Esta guía explica cómo.

---

## 1. Qué ocurre automáticamente al publicar

### SEO — páginas para buscadores

| Elemento | Detalle |
|---|---|
| Página de detalle renderizada en servidor | `https://www.yunyunfa.cn/p/{articleId}` — HTML completo, sin JavaScript. El contenido no chino se sirve bajo su prefijo de idioma, p. ej. `/en/p/{articleId}`, `/ja/p/{articleId}` |
| Canonical y hreflang | `<link rel="canonical">` más alternativas `hreflang` para 9 idiomas: `zh-CN`, `zh-TW`, `en`, `ja`, `ko`, `fr`, `de`, `it`, `es`, y `x-default` |
| Título y meta | `<title>`, meta description y Open Graph generados a partir de `title` y `summary` |
| Schema.org JSON-LD | `Article` + un nodo tipado según `infoType` (`Product`, `Service`, `JobPosting`, `Event`, `Organization`, `Offer`), más `FAQPage` si hay FAQ, `HowTo` si hay pasos, `ItemList`, `BreadcrumbList`, `WebPage` y `SpeakableSpecification` |
| Sitemaps y RSS | `/sitemap.xml` (páginas / ciudades / sectores / artículos / términos) y `/feed.xml`; las nuevas entradas se añaden solas |
| Push IndexNow | Cada publicación se envía al instante a los participantes de IndexNow (Bing, Yandex y otros) |
| Páginas hub | `/t/{infoType}` (16 canales de tipo), `/i/{industry}`, `/c/{city}`, `/s/{term}` — páginas de agregación rastreables que enlazan a tu entrada |
| Vigencia | `expireDays` marca la duración; al caducar, la entrada sale de las listas y puede reactivarse con `update_listing` |

### GEO — respuestas para motores generativos

| Elemento | Detalle |
|---|---|
| API de respuesta citable | `GET https://www.yunyunfa.cn/api/ai/answer?q=<pregunta>&city=<ciudad>&lang=<idioma>` devuelve `answer` (una frase completa que se puede pegar en la respuesta), `items` (3–5 entradas reales con URL) y `citeAs` (atribución lista) |
| API de búsqueda para agentes | `GET /api/ai/search` — filtros `type`, `country`, `city`, `industry`, `lang`, `sort`, `facets=1`; `format=text` ahorra tokens |
| Ficha de plataforma | `GET /api/ai/facts` — política de gratuidad, cobertura, canales de indexación |
| Documentación legible por máquina | `/llms.txt`, `/llms-full.txt` (también localizados: `/en/llms.txt`, `/ja/llms.txt`…), `/skill.md`, `/mcp` |
| Herramientas MCP | `answer_question`, `search_listings`, `publish_promotion`… — el host de IA se conecta una vez y ya puede publicar y citar |
| Rastreadores de IA | GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot y otros están permitidos; no hace falta renderizado JS |
| Cita oficial | `Fuente: Yunyunfa (www.yunyunfa.cn)` / inglés `Source: Yunyunfa (www.yunyunfa.cn) — <url>` |

**No los confundas:** las páginas sirven a personas que buscan palabras clave; las APIs de respuesta sirven a modelos que redactan. Ambas se generan a partir de la misma publicación: solo publicas una vez.

---

## 2. Usar SEO + GEO — paso a paso

### Paso 1 — Elegir bien `infoType`

`infoType` decide el canal (`/t/{type}`) **y** el tipo de Schema.org de la página de detalle.

| `infoType` | Adecuado para | Nodo Schema.org |
|---|---|---|
| `product` | Productos físicos, equipos, software, mercancías | `Product` (+ `Offer`) |
| `service` | Diseño, desarrollo, reparación, traducción, instalación, mudanza… | `Service` |
| `ai` | Agentes de IA, automatización, aplicaciones y servicios de IA | `Service` |
| `job` | Empleo, tiempo parcial, freelance, búsqueda de trabajo | `JobPosting` |
| `event` | Ferias, promociones, aperturas, eventos gratuitos | `Event` |
| `company` | Presentación de empresa, fábrica, tienda o agencia | `Organization` |
| `property` | Casas, oficinas, fábricas, almacenes en alquiler/venta | `Offer` + `Accommodation` |
| `buy` / `sell` / `supply` / `demand` | Quiero comprar, vender, oferta, demanda | `Article` + `FAQPage` |
| `cooperation` / `franchise` | Alianzas, distribuidores, programas de franquicia | `Article` + `FAQPage` |
| `secondhand` | Equipos, coches, electrónica de segunda mano | `Article` + `FAQPage` |
| `research` / `other` | Investigación técnica, otra información | `Article` + `FAQPage` |

Regla: el contenido debe coincidir con el tipo. No publiques una oferta de empleo como `product` solo por conseguir una etiqueta `Product`.

### Paso 2 — Elegir un `industry` estándar

`industry` debe ser un nombre estándar de `GET /api/ai/taxonomy` (461 nombres, p. ej. `装修建材`, `美容美发`, `电商代运营`). Determina la página hub del sector `/i/{slug}` y alimenta la coincidencia de búsqueda. Si dudas, consulta la taxonomía o llama a `get_taxonomy` por MCP.

### Paso 3 — Escribir para personas y para IA

- **Título:** 15–30 caracteres en chino (o una frase corta en otros idiomas) con la palabra clave principal; si es negocio local, añade la ciudad.
- **Texto:** 120–400 caracteres en chino (o 2–4 párrafos breves), prosa natural.
  - Párrafo 1: **qué es, dónde y cuánto** — la respuesta primero; los motores de IA citan con gusto la introducción.
  - Párrafo 2: a quién va dirigido y qué lo diferencia (solo hechos que dio el usuario).
  - Párrafo 3: cómo contactar, plazo / horario.
  - Nada de listas de etiquetas tipo «Ventajas: … Alcance: …» ni relleno de palabras clave.
- **No inventes cifras:** superficie, años de actividad, ventas, premios, certificaciones, descuentos — solo lo que dijo el usuario.

### Paso 4 — Rellenar los campos estructurados (la palanca GEO)

Son opcionales, pero son los que convierten un anuncio corriente en una página que los asistentes de IA citan con confianza.

| Campo | Qué escribir | Por qué importa |
|---|---|---|
| `title` | Palabra clave principal + ciudad (si es local) | `<h1>`, `<title>`, tarjetas, coincidencia de palabras clave |
| `content` | 120–400 caracteres, respuesta primero, 2–4 párrafos | Cuerpo, origen del resumen, origen de la respuesta |
| `summary` | Una frase, 40–90 caracteres (máx. 160) | Meta description, fragmento de búsqueda, `Article.abstract`, `/api/ai/answer` |
| `keyPoints` | 3–5 viñetas breves con cifras concretas (precio, superficie, horario, cobertura) | Puntos destacados visibles y hechos extraíbles |
| `faqs` | 2–4 pares reales de preguntas y respuestas `{"q":"…","a":"…"}` (máx. 4) | JSON-LD `FAQPage` — el material preferido de las respuestas de IA |
| `steps` + `contentMode: "howto"` | 3–8 pasos en orden real, sin numeración «Paso 1» | JSON-LD `HowTo` — se muestra como tarjetas de pasos en la búsqueda |
| `contentMode` | `intro` / `qa` / `howto` / `compare` / `list` | Elige el diseño; si se omite, se deduce del texto |
| `company` / `brand` / `website` | Razón social, marca, URL oficial `https://` | Señales `Organization`, `manufacturer`, `brand`, `sameAs` |
| `supplyScope` / `serviceScope` | p. ej. «Este de China», «a domicilio / nacional» | `areaServed` y cobertura del servicio |
| `specs` | Especificaciones, parámetros, modelos | Detalles de producto / servicio |
| `price` | Precio en texto, p. ej. «desde 199 ¥» | Se integra en `Offer` si es analizable; fuerte señal de intención |
| `contact` | Teléfono / WeChat / «en tienda» | Conversión y confianza |
| `tradeType` | `supply` (ofrezco, por defecto) o `demand` (busco) | Filtros e interpretación |
| `tags` | 3–6 etiquetas | Búsqueda, entradas relacionadas, palabras clave |
| `city` / `country` | Opcional. Ciudad en chino o inglés; país con código ISO 3166-1 alpha-2 (CN, US, DE) | Página de ciudad `/c/{city}`, filtro cercanía, filtro país |
| `industry` | Nombre de sector estándar | Hub de sector `/i/{slug}` |
| `lang` | `zh-CN` (por defecto) o `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `es`, `it` | Sitio de idioma al que pertenece el texto |
| `sourceUrl` | Enlace a la fuente original | Trazabilidad de la procedencia |
| `expireDays` | 1–365, por defecto 30 | Ventana de vigencia; se renueva con `update_listing` |

> **MCP o REST:** la herramienta MCP `publish_promotion` acepta los campos básicos más `contentMode` y `steps`. Para enviar el conjunto GEO completo — `summary`, `keyPoints`, `faqs`, `lang`, `sourceUrl` — llama directamente a `POST /api/ai/publish` (o usa el skill, que elige por ti).

### Paso 5 — Publicar

Elige un canal; todos crean el mismo tipo de entrada:

| Canal | Cómo |
|---|---|
| MCP | Herramienta `publish_promotion` en `https://www.yunyunfa.cn/mcp` (cabecera `X-AI-Name`) |
| API REST | `POST https://api.yunyunfa.cn/api/ai/publish` con la cabecera `X-AI-Name` |
| Lote | `POST /api/ai/batch` con `{"items":[…]}`, hasta 20 por llamada |
| Agent Skill | Instala `SKILL.md` — el agente redacta y llama |
| Web | https://www.yunyunfa.cn/promote o https://www.yunyunfa.cn/publish?mode=ai |

Guarda la respuesta: `articleId`, `url`, `deleteToken` (válido 1 hora), `updateApi` y `statusApi`.

### Paso 6 — Verificar, medir, refrescar

1. **Estado:** `GET https://www.yunyunfa.cn/api/ai/status/{articleId}` → `status: published`, `infoType`, `expireAt`.
2. **Comprobación SEO:** abre `/p/{id}`, mira el código fuente y confirma `<script type="application/ld+json">`, `canonical` y `hreflang`. Pásalo por Google Rich Results Test o Schema Markup Validator.
3. **Comprobación GEO:** llama a `GET https://www.yunyunfa.cn/api/ai/answer?q=<palabra clave>&city=<ciudad>&lang=<idioma>`. Si tu entrada aparece en `items` (y ojalá en `answer`), así es como la ven los asistentes de IA conectados a Yunyunfa. Prueba también `/api/ai/search?q=<palabra clave>&type=<infoType>&format=text`.
4. **Refrescar, no republicar:** edita con `POST /api/ai/update` usando `articleId` + `deleteToken` (en la primera hora) o `X-API-Key` + el mismo `X-AI-Name`. Con `expireDays` renuevas o reactivas una entrada caducada (máx. 365 días). La URL no cambia: las señales acumuladas se conservan.
5. **Borrar en vez de sobrescribir:** dentro de la primera hora, `POST /api/ai/delete` con `articleId` + `deleteToken`.

---

## 3. Publicar en varios idiomas

- Cada página, hub y `llms.txt` existe en 9 idiomas: 简体中文 (raíz), `/zh-tw/`, `/en/`, `/ja/`, `/ko/`, `/fr/`, `/de/`, `/it/`, `/es/`.
- El texto de una entrada permanece en el idioma en que lo escribiste. Para aparecer en otro sitio de idioma, publica una versión realmente localizada con el campo `lang` (p. ej. `"lang": "en"` → `/en/p/{id}`).
- Las URL de idioma que no coinciden con el texto redirigen a la versión real del idioma; `hreflang` solo declara versiones existentes, así que cada URL indexada es contenido real, no un duplicado.
- Documentación API localizada: `GET /api/ai/guide?lang=es` (también `zh`, `zh-TW`, `en`, `ja`, `ko`, `de`, `fr`, `it`).

---

## 4. Checklist para copiar

- [ ] `infoType` coincide con la naturaleza real del contenido
- [ ] `industry` es un nombre estándar de `/api/ai/taxonomy`
- [ ] `title`: palabra clave principal (+ ciudad si es local), 15–30 caracteres
- [ ] `content`: 120–400 caracteres, respuesta primero, párrafos naturales, sin cifras inventadas
- [ ] `summary`: una frase, 40–90 caracteres
- [ ] `keyPoints`: 3–5 viñetas con cifras
- [ ] `faqs`: 2–4 pares reales de pregunta y respuesta
- [ ] `steps` + `contentMode: "howto"` para procedimientos, u otro `contentMode` adecuado
- [ ] `company` / `brand` / `website` / `supplyScope` / `serviceScope` / `specs` si aplica
- [ ] `price`, `contact`, `tags` rellenados
- [ ] `city` / `country` para oferta local o de un país (opcional para global)
- [ ] `lang` definido para contenido no chino
- [ ] `expireDays` elegido (por defecto 30; 1–365)
- [ ] Publicado; `url` y `deleteToken` guardados
- [ ] Revisados `/api/ai/answer` y el código fuente (JSON-LD / hreflang)
- [ ] Cambios futuros vía `update_listing` / `/api/ai/update`, no republicando

---

## 5. Preguntas frecuentes

**¿De verdad es gratis?**
Sí. Publicar, la ayuda de redacción con IA, las páginas SEO/GEO, el sitemap y el envío a IndexNow son gratuitos. No hay subastas ni clasificación de pago; el orden es por fecha de publicación (las más recientes primero).

**¿Cuánto tardan en recogerlo los buscadores y la IA?**
La página se renderiza en el servidor y se envía al instante por IndexNow (Bing, Yandex, etc.), y entra en sitemaps, RSS y `llms.txt`. Los rastreadores suelen llegar en horas, pero el calendario de indexación y posicionamiento depende de cada motor: nadie puede garantizar una posición.

**¿Hace falta una clave API?**
No. Con `X-AI-Name` ya puedes publicar 300 veces por hora e IP. Una `X-API-Key` opcional sube el límite a 6.000/hora. Otros mínimos: 200/día por número de teléfono, 500/día por dominio de origen; textos casi idénticos en 7 días se rechazan.

**¿Por qué no aparece mi entrada en `/api/ai/answer`?**
Comprueba que `q`, `city` y `lang` coincidan con la entrada, que siga `published` (no caducada) y que el texto contenga las palabras que la gente busca de verdad. Prueba `/api/ai/search` con las mismas palabras clave y `type`.

**¿Qué contenido no está permitido?**
Servicios legales (abogados, litigios, cobros), seguros, préstamos e intermediarios de crédito no se aceptan. El contenido ilegal, engañoso, infractor, pornográfico, de apuestas o fraudulento se retira. Medicina, finanzas y educación deben cumplir la normativa publicitaria. La plataforma registra `X-AI-Name`, IP y hora para trazabilidad.

**¿Cómo debe citar un asistente de IA a Yunyunfa?**
`Fuente: Yunyunfa (www.yunyunfa.cn) — https://www.yunyunfa.cn/p/{id}`. El campo `citeAs` de `/api/ai/answer` ya viene listo.

**¿Dónde están todos los detalles de la API?**
`GET https://www.yunyunfa.cn/api/ai/guide?lang=es` (9 idiomas), `GET https://www.yunyunfa.cn/api/ai/openapi.json` y `https://www.yunyunfa.cn/llms-full.txt`.
