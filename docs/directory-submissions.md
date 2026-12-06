# Distribution & Marketplace Submission Kit

Ready-to-paste, proof-first submission packets for MCP directories, RapidAPI Hub, and developer launch channels. Every claim below maps directly to verified live runs, recorded test outputs, and deployed public endpoints.

## Canonical Inventory & Links (Verify Before Posting)

- **Apify Store Status:** **5 live Apify Actors + 5 queued for Store Listing** (deployed and Pay-Per-Event monetized, waiting on Apify's Store publication window). Do not link the 5 queued Actors as public Apify Store listings until publication completes.
- **5 Live Apify Store Actors (`?fpr=wn3iw2`):**
  1. [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~shopify-store-intel-actor`)
  2. [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~ats-jobs-intel-actor`)
  3. [Workday & SmartRecruiters Enterprise ATS Jobs](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) (`potent_armadillo_rf6~workday-smartrecruiters-ats-actor`)
  4. [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~app-store-intel-actor`)
  5. [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~google-play-intel-actor`)
- **5 Deployed Actors Queued for Store Listing (Slug Reference Only):**
  6. `potent_armadillo_rf6/woocommerce-store-intel-actor`
  7. `potent_armadillo_rf6/bluesky-social-intel-actor`
  8. `potent_armadillo_rf6/hacker-news-intel-actor`
  9. `potent_armadillo_rf6/apple-podcasts-intel-actor`
  10. `potent_armadillo_rf6/steam-games-intel-actor`
- **Public Hub & Repos:**
  - MCP Server Repo: `https://github.com/randysalars/signal-feeds-mcp`
  - n8n Templates & Starters Repo: `https://github.com/randysalars/apify-n8n-templates`
  - Signal Feeds Hub Portal: `https://signal-feeds-hub.randy-232.workers.dev`
  - OpenAPI 3.1 Spec: `https://signal-feeds-hub.randy-232.workers.dev/openapi.json`
  - LLM Index (`/llms.txt`): `https://signal-feeds-hub.randy-232.workers.dev/llms.txt`
  - Public Catalog & Drops: `https://signal-feeds-hub.randy-232.workers.dev/api/v1/catalog` and `https://signal-feeds-hub.randy-232.workers.dev/api/v1/drops`

---

## 1. MCP Directories (`randysalars/signal-feeds-mcp`)

> **Pre-submit check:** Confirm the `main` branch commit and installation instructions are live on `https://github.com/randysalars/signal-feeds-mcp` before submitting to automated directory indexers (`smithery.ai`, `glama.ai`, `mcp.so`).

### 1A. Smithery (`smithery.ai`)

- **Repository URL:** `https://github.com/randysalars/signal-feeds-mcp`
- **Server Display Name:** `Signal Feeds MCP`
- **Tagline (1-line):** Zero-dependency MCP server for 10 browserless Apify B2B intelligence Actors and live Signal Feeds Hub drops.
- **Categories / Tags:** `b2b-data`, `web-scraping`, `apify`, `ecommerce`, `hiring`, `app-reviews`, `openapi`
- **Supported Clients:** Claude Desktop, Cursor, Windsurf, Gemini CLI
- **Description (Paste into Smithery):**

```text
Signal Feeds MCP is a zero-dependency Model Context Protocol server for querying live B2B intelligence datasets and triggering browserless Apify Pay-Per-Event Actors across 6 normalized suites:

1. ecommerce: Shopify and WooCommerce store detection, tech stack (24+ apps), public contacts, social handles, and XML sitemap catalog counts.
2. hiring: Normalized jobs and salary bands across Greenhouse, Lever, Ashby, Workday, SmartRecruiters, and Hacker News Who's Hiring.
3. mobile: Apple App Store and Google Play metadata, top charts, and server-side rating-filtered 1-2 star customer reviews.
4. social: Bluesky AT Protocol profiles, bio emails, feeds, threads, and Hacker News stories/comments.
5. podcasts: Apple Podcasts show metadata, top charts, and RSS host contact emails (itunes:email).
6. gaming: Steam deals, regional pricing, and live concurrent player counts.

Inventory status: 5 Apify Actors are live on Apify Store and 5 deployed, PPE-monetized Actors are queued for Store Listing. Public sample endpoints on Signal Feeds Hub (https://signal-feeds-hub.randy-232.workers.dev) require no API key; live Actor execution uses your Apify token.
```

### 1B. MCP.so (`mcp.so`)

- **Title:** `Signal Feeds MCP`
- **GitHub URL:** `https://github.com/randysalars/signal-feeds-mcp`
- **Short Summary:** Zero-dependency MCP server connecting Claude Desktop, Cursor, Windsurf, and Gemini CLI to 10 browserless Apify B2B intelligence Actors (5 live on Apify Store + 5 queued for Store Listing) and Signal Feeds Hub JSON/CSV drops.
- **Related Links:**
  - Portal & Sample Explorer: `https://signal-feeds-hub.randy-232.workers.dev`
  - OpenAPI 3.1 Spec: `https://signal-feeds-hub.randy-232.workers.dev/openapi.json`
  - `/llms.txt`: `https://signal-feeds-hub.randy-232.workers.dev/llms.txt`
  - n8n & Python Starters: `https://github.com/randysalars/apify-n8n-templates`
- **Submission Description:**

```text
Connect AI assistants (Claude Desktop, Cursor, Windsurf, Gemini CLI) directly to normalized B2B data feeds and fast HTTP-only Apify Actors with zero headless browser overhead.

Capabilities:
- Read public Signal Feeds Hub catalog, drop freshness timestamps, and live JSON/CSV samples across 6 suites (ecommerce, hiring, mobile, social, podcasts, gaming).
- Trigger Apify Pay-Per-Event Actors via REST with server-side filtering before billing (e.g., onlyShopify, onlyWooCommerce, reviewsOnly + maxRating: 2).
- Covers 5 live Apify Store Actors (Shopify Store Intel, Greenhouse/Lever/Ashby ATS, Workday/SmartRecruiters ATS, Apple App Store Intel, Google Play Intel) plus 5 deployed PPE Actors queued for Store Listing (WooCommerce, Bluesky, Hacker News, Apple Podcasts, Steam).
```

### 1C. Glama (`glama.ai/mcp/servers`)

- **Repository URL:** `https://github.com/randysalars/signal-feeds-mcp`
- **Server Name:** `signal-feeds-mcp`
- **Description:**

```text
Zero-dependency Model Context Protocol server for 10 browserless Apify Pay-Per-Event B2B intelligence Actors (5 live on Apify Store + 5 queued for Store Listing) and the Signal Feeds Hub OpenAPI 3.1 gateway (https://signal-feeds-hub.randy-232.workers.dev). Exposes normalized schemas across e-commerce store enrichment, 5-platform ATS + HN hiring, iOS/Android app reviews, Bluesky profiles, Apple Podcasts RSS emails, and Steam live player counts.
```

- **Environment / Auth Notes:**
  - Public hub sample & catalog reads: no authentication required.
  - Full weekly suite downloads: requires `SIGNAL_FEEDS_API_KEY`.
  - Live Apify Actor runs: requires `APIFY_API_TOKEN` (Pay-Per-Event billing on Apify).

### 1D. `awesome-mcp-servers` Pull Request Entry

- **PR Title:** `Add signal-feeds-mcp (B2B e-commerce, ATS hiring, app reviews, social, podcasts, gaming)`
- **Target Category:** `Aggregators` or `Search & Data Extraction` (match the target repository's active section heading)
- **Markdown Bullet (Paste into README):**

```markdown
- [randysalars/signal-feeds-mcp](https://github.com/randysalars/signal-feeds-mcp) - Zero-dependency MCP server for 10 browserless Apify B2B intelligence Actors (5 live on Apify Store, 5 queued for Store Listing) and [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev) JSON/CSV drops across e-commerce, ATS hiring, app reviews, Bluesky/HN, Apple Podcasts, and Steam.
```

- **PR Body:**

```markdown
Adds [randysalars/signal-feeds-mcp](https://github.com/randysalars/signal-feeds-mcp):
- Zero external runtime dependencies; compatible with Claude Desktop, Cursor, Windsurf, and Gemini CLI.
- Wraps Signal Feeds Hub public discovery/sample endpoints (`/api/v1/catalog`, `/api/v1/drops`, `/api/v1/samples/{suite}`, `/llms.txt`, `/openapi.json`) and 10 browserless Apify Pay-Per-Event Actors (5 live on Apify Store + 5 deployed and queued for Store Listing).
- Companion n8n templates and zero-dependency Python starters live at [randysalars/apify-n8n-templates](https://github.com/randysalars/apify-n8n-templates).
```

---

## 2. RapidAPI Hub Listing Copy

- **API Title:** `Signal Feeds Hub — B2B E-Commerce, ATS Hiring & App Review Intelligence`
- **Category:** `Data` / `Business`
- **Base URL:** `https://signal-feeds-hub.randy-232.workers.dev`
- **OpenAPI 3.1 Import URL:** `https://signal-feeds-hub.randy-232.workers.dev/openapi.json`
- **Short Description (156 chars):**

```text
Browserless B2B intelligence API across 6 suites: Shopify/WooCommerce leads, 5-ATS + HN jobs, iOS/Android 1-2 star reviews, Bluesky, Podcasts, and Steam.
```

- **Long Description (Paste into RapidAPI Overview / Docs):**

```markdown
Signal Feeds Hub is a Cloudflare Workers OpenAPI 3.1 gateway providing normalized JSON and RFC 4180 CSV datasets across 6 B2B intelligence suites, backed by 10 zero-login, browserless Apify Pay-Per-Event Actors (5 live on Apify Store + 5 deployed and queued for Store Listing).

### Normalized Data Suites (6)
- `ecommerce`: Shopify and WooCommerce store detection, 24+ installed marketing/support apps, public contact emails, social links, and XML sitemap catalog counts.
- `hiring`: Normalized job postings, remote flags, and disclosed salary ranges across Greenhouse, Lever, Ashby, Workday, SmartRecruiters, and Hacker News Who's Hiring.
- `mobile`: Apple App Store and Google Play metadata, top charts, keyword rankings, and server-side rating-filtered customer reviews.
- `social`: Bluesky AT Protocol profiles, bio emails, posts, and threads plus Hacker News stories and hiring leads.
- `podcasts`: Apple Podcasts show metadata, top charts, and RSS host contact emails (`itunes:email`).
- `gaming`: Steam featured deals, regional pricing, and live concurrent player counts.

### Key Endpoints
- `GET /api/v1/health`: Service status and live/pending Actor counters.
- `GET /api/v1/catalog`: Full 10-Actor inventory and weekly B2B feed plans (`?suite=` and `?status=` filters).
- `GET /api/v1/drops`: Live KV drop metadata and freshness timestamps per suite.
- `GET /api/v1/samples/{suite}`: Up to 5 verbatim sample records per suite in JSON or CSV (`?format=csv`).
- `GET /api/v1/downloads/{suite}?format=json|csv`: Full weekly dataset download (authenticated).
- `POST /api/v1/feeds/{suite}`: Live Actor trigger or `?preview=1` dry-run payload inspection (authenticated via `X-RapidAPI-Proxy-Secret` or `X-API-Key`).

### Self-Serve Apify Store Actors (5 Live + 5 Queued)
Live on Apify Store:
- Shopify Store Intel: https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2
- Greenhouse, Lever & Ashby ATS Jobs: https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2
- Workday & SmartRecruiters Enterprise ATS: https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2
- Apple App Store Apps, Reviews & Charts: https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2
- Google Play Store Apps, Search & Reviews: https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2

Deployed & PPE-monetized (Queued for Store Listing):
- `potent_armadillo_rf6/woocommerce-store-intel-actor`
- `potent_armadillo_rf6/bluesky-social-intel-actor`
- `potent_armadillo_rf6/hacker-news-intel-actor`
- `potent_armadillo_rf6/apple-podcasts-intel-actor`
- `potent_armadillo_rf6/steam-games-intel-actor`

Machine-readable docs: https://signal-feeds-hub.randy-232.workers.dev/llms.txt and https://signal-feeds-hub.randy-232.workers.dev/openapi.json.
```

### Suggested RapidAPI Pricing Tiers

Configure exact monthly request caps and hard limits in RapidAPI Provider Dashboard to match upstream Apify Pay-Per-Event run costs:

| Tier | Monthly Price | Intended Access Scope | Suggested Endpoint Policy |
| --- | --- | --- | --- |
| **Basic** | `$0 / mo` | Evaluation, schema verification, and sample inspection | Public `GET /api/v1/health`, `/catalog`, `/drops`, `/samples/{suite}` (up to 5 records/suite), plus `POST /api/v1/feeds/{suite}?preview=1` dry runs |
| **Pro** | `$29 / mo` | Solo developers and small n8n/Python automations | Adds `GET /api/v1/downloads/{suite}` weekly drops + capped monthly `POST /api/v1/feeds/{suite}` live runs |
| **Ultra** | `$79 / mo` | Agencies, RevOps, and recurring multi-suite pipelines | Higher monthly quota for live `POST /api/v1/feeds/{suite}` triggers across all 6 suites + full JSON/CSV weekly drops |
| **Mega** | `$199 / mo` | Production integrations and high-frequency batch runs | High-volume monthly quota, higher burst rate limit, and priority multi-suite sync access |

---

## 3. Developer Community Launch Posts

### 3A. Show HN Draft

**Title:** `Show HN: Browserless Apify + n8n + MCP pipelines for Shopify, ATS jobs, and app reviews`

**Body:**

```text
I built a set of HTTP-only data extraction pipelines that avoid headless browsers for common B2B intelligence sources: e-commerce storefronts, 5 ATS job platforms, mobile app reviews, Bluesky, Hacker News Who's Hiring, Apple Podcasts, and Steam.

Why skip browsers here:
- Shopify `/products.json` and WooCommerce `/wp-json/wc/store/v1/products` increasingly return 403/429. Parsing homepage HTML, JSON-LD Organization schemas, 1-hop contact pages, and `/sitemap.xml` child sitemaps gives reliable catalog counts and app stack detection without Playwright.
- Greenhouse, Lever, Ashby, Workday CXS, SmartRecruiters, Apple App Store feeds, Google Play, Bluesky AT Protocol XRPC, and Steam all expose public JSON/XML endpoints directly.
- Filtering happens server-side before dataset push (`onlyShopify`, `onlyWooCommerce`, `reviewsOnly` + `maxRating: 2`), so unwanted rows are never billed.

What is live today:
- 8 import-ready n8n workflow JSONs + 8 zero-dependency Python CLI starters (`--dry-run` prints exact REST payloads before spending credits): https://github.com/randysalars/apify-n8n-templates
- Signal Feeds Hub (Cloudflare Workers OpenAPI 3.1 gateway + live JSON/CSV samples + `/llms.txt`): https://signal-feeds-hub.randy-232.workers.dev
- Zero-dependency MCP server for Claude Desktop, Cursor, Windsurf, and Gemini CLI: https://github.com/randysalars/signal-feeds-mcp
- Apify inventory: 5 Actors are live on Apify Store today, and 5 additional deployed PPE Actors are queued for Store Listing (waiting on Apify's Store publication cap).

Measured single-batch runs from Apify logs (platform compute, excluding PPE event fees):
- Shopify Store Intel (`KWFN4cjA80eQOdPrq`, 3 stores): 9.2s, $0.000485 compute
- Greenhouse/Lever/Ashby ATS (`VtHX5nbecyIjE82pX`, 3 boards / 15 jobs): 4.3s, $0.000408 compute
- Workday & SmartRecruiters (`dfMm7gOO8SCJdHwsa`, 4 enterprise boards): 8.0s, $0.000502 compute ($0.023 PPE)
- Apple App Store (`ySF8MNNPPrwQcYh4D`, 2 apps + 10 reviews): 3.8s, $0.000374 compute
- Google Play (`CLvzThZaR1KfteqRg`, 2 apps + 10 reviews): 3.5s, $0.000367 compute

Happy to share the n8n Code node schemas or sitemap parsing trade-offs.
```

### 3B. `r/n8n` Post Draft

**Title:** `I built 8 import-ready n8n workflows + zero-dep Python starters + an MCP server for browserless scraping (Shopify, 5 ATS platforms, App Reviews, Bluesky, HN, Podcasts, Steam)`

**Body:**

```markdown
Sharing a clean open-source template repo for n8n builders who are tired of maintaining Playwright/Puppeteer containers or brittle CSS selectors:

- **n8n Templates & Python Starters:** https://github.com/randysalars/apify-n8n-templates
- **Live JSON/CSV Samples, OpenAPI 3.1 & `/llms.txt`:** https://signal-feeds-hub.randy-232.workers.dev
- **MCP Server (Claude Desktop, Cursor, Windsurf, Gemini CLI):** https://github.com/randysalars/signal-feeds-mcp

Every workflow uses standard n8n `httpHeaderAuth` credentials (no hardcoded tokens), includes canvas Sticky Notes explaining node wiring, and pairs 1:1 with a zero-dependency Python CLI starter that supports `--dry-run` and matches the n8n Code node normalization output (verified in unit tests against both Python and Node.js).

### Current Apify Actor Status (5 Live on Store + 5 Queued for Store Listing)

**Live on Apify Store now:**
1. **Shopify + Klaviyo Lead Enrichment -> Google Sheets:** [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2)
2. **5-Platform Competitor Hiring & Salary Radar -> Slack + Sheets:** [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) + [Workday & SmartRecruiters Enterprise ATS](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2)
3. **iOS & Android 1-2 Star Review Pain-Point Miner -> Slack:** [Apple App Store Intel](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) + [Google Play Intel](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2)

**Deployed & PPE-monetized; queued for Apify Store Listing:**
4. **WooCommerce & WordPress Store Leads -> Slack / CRM:** `potent_armadillo_rf6/woocommerce-store-intel-actor`
5. **Hacker News Who's Hiring Remote Radar -> Slack + Sheets:** `potent_armadillo_rf6/hacker-news-intel-actor`
6. **Bluesky Brand & Bio Email Monitor -> Slack:** `potent_armadillo_rf6/bluesky-social-intel-actor`
7. **Apple Podcasts Outreach Emails -> Sheets CRM + Slack:** `potent_armadillo_rf6/apple-podcasts-intel-actor`
8. **Steam Deals (30%+ Off) & Live Player Count (1,000+) -> Slack / Discord:** `potent_armadillo_rf6/steam-games-intel-actor`

Let me know if you want to see any additional CRM/webhook target nodes added to the workflows.
```

### 3C. `r/webscraping` Technical Benchmark Post

**Title:** `Benchmarking 7 browserless HTTP/JSON/sitemap scraping runs vs headless browsers (Shopify, WooCommerce, Workday/Greenhouse, iOS & Android reviews)`

**Body:**

```markdown
Over the last few builds, I moved 10 data pipelines off headless browsers onto plain HTTP + JSON/XML/sitemap parsers deployed as Pay-Per-Event Apify Actors, fronted by a Cloudflare Workers OpenAPI 3.1 gateway and a zero-dependency MCP server.

Current status for transparency: **5 Apify Actors are live on Apify Store** and **5 deployed PPE Actors are queued for Store Listing**. All benchmarks below come directly from recorded Apify run IDs on public targets.

### Architectural Notes (Why No Headless Browser)
1. **E-commerce (`Shopify` / `WooCommerce`):** `/products.json` and `/wp-json/wc/store/v1/products` routinely return HTTP 403/429. Instead of rendering JS, the Actors parse homepage HTML, JSON-LD `Organization` schemas, 1-hop contact URLs (`/contact`, `/contact-us`, `/pages/contact`, `/about`), and `/sitemap.xml` / `/sitemap_index.xml` / `/wp-sitemap.xml` child product sitemaps.
2. **Enterprise ATS (`Workday` / `SmartRecruiters` / `Greenhouse` / `Lever` / `Ashby`):** Queries Workday CXS and public ATS JSON APIs directly, normalizing salary bands and remote flags into one schema.
3. **App Store & Google Play Reviews:** Uses official feeds with server-side `reviewsOnly: true`, `minRating: 1`, and `maxRating: 2` filtering before dataset push so 3-5 star reviews never hit billing.

### Verified Run Benchmarks

| Actor & Status | Run ID | Target Scope | Runtime | Platform Usage / Compute | Observed Output & PPE Notes |
| --- | --- | --- | --- | --- | --- |
| [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) *(Live)* | `KWFN4cjA80eQOdPrq` | `3/3` stores (`gymshark.com`, `allbirds.com`, `ridge.com`) | `9.187s` | `$0.000485` total (`$0.000255` CU) | Extracted emails + sitemap catalog counts (`8,184`, `645`, `2,760`); PPE: `actor-start` (`$0.005`), `store-enriched` (`$0.005`), `contact-page-deep-scan` (`$0.002`) |
| `woocommerce-store-intel-actor` *(Queued)* | `qQx1ft7sPqrASJugV` | `3/3` stores (`trufru.com`, `lunchconcept.com`, `brodo.com`) | `6.629s` | `$0.000311` total (`$0.000184` CU) | Unmonetized baseline run; extracted themes, plugins (`Klaviyo`, `Elementor`, `WooPayments`, `Yoast SEO`), catalogs (`117`, `518`) |
| `woocommerce-store-intel-actor` *(Queued)* | `iskdnWDqU53VaAucu` | `2/2` stores (`brodo.com`, `trufru.com`) | `4.176s` | `$0.000335` total (`$0.000116` CU) | `$0.019` gross PPE (`1x actor-start`, `2x store-enriched`, `2x contact-page-deep-scan`); product count (`117`) |
| [Greenhouse, Lever & Ashby ATS](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) *(Live)* | `VtHX5nbecyIjE82pX` | 3 boards (`stripe`, `openai`, `palantir`; `15` items) | `4.295s` | `$0.000408` total | Normalized `salaryMin`/`salaryMax`, `isRemote`, `applyUrl` |
| [Workday & SmartRecruiters ATS](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) *(Live)* | `dfMm7gOO8SCJdHwsa` | `4/4` boards (`Nvidia wd5`, `Salesforce wd12`, `BoschGroup`, `Equinox`) | `7.978s` | `$0.000502` total (`$0.000222` CU) | `$0.023` PPE (`1x actor-start` `$0.005` + `12x job-scraped` `$0.0015`) |
| [Apple App Store Intel](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) *(Live)* | `ySF8MNNPPrwQcYh4D` | `2` apps + `10` reviews (`12` items, `reviewsOnly: false`) | `3.765s` | `$0.000374` total | `$0.005` start + `$0.002/app` + `$0.0005/review` |
| [Google Play Intel](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) *(Live)* | `CLvzThZaR1KfteqRg` | `2` apps + `10` reviews (`12` items, `reviewsOnly: false`) | `3.454s` | `$0.000367` total | `$0.005` start + `$0.002/app` + `$0.0005/review` |

### Links to Code & Live Samples
- **n8n Workflows & Zero-Dep Python Starters (`--dry-run`):** https://github.com/randysalars/apify-n8n-templates
- **Live JSON/CSV Samples, OpenAPI 3.1 & `/llms.txt`:** https://signal-feeds-hub.randy-232.workers.dev (samples at `/api/v1/samples/{suite}`)
- **Zero-Dependency MCP Server:** https://github.com/randysalars/signal-feeds-mcp

Happy to compare notes on sitemap fallbacks, Workday CXS pagination, or AT Protocol XRPC extraction.
```
