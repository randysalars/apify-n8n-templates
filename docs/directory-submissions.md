# Distribution & Marketplace Submission Kit

Ready-to-paste, proof-first submission packets for MCP directories, RapidAPI Hub, and developer launch channels. Every claim below maps directly to verified live runs, recorded test outputs, and deployed public endpoints.

## Canonical Inventory & Links (Verify Before Posting)

- **Apify Store Status:** **All 15 Apify Actors are Live on Apify Store** (Batch 1-2 complete; 0 queued in this template set).
- **15 Live Apify Store Actors (`?fpr=wn3iw2`):**
  1. [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~shopify-store-intel-actor`)
  2. [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~ats-jobs-intel-actor`)
  3. [Workday & SmartRecruiters Enterprise ATS Jobs](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) (`potent_armadillo_rf6~workday-smartrecruiters-ats-actor`)
  4. [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~app-store-intel-actor`)
  5. [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~google-play-intel-actor`)
  6. [WooCommerce & WordPress Store Leads & Tech Stack Intel](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~woocommerce-store-intel-actor`)
  7. [Bluesky Profiles, Author Feeds & Threads Scraper](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~bluesky-social-intel-actor`)
  8. [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~hacker-news-intel-actor`)
  9. [Apple Podcasts Shows, Top Charts & RSS Episodes Scraper](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~apple-podcasts-intel-actor`)
  10. [Steam Games, Pricing, Deals & Live Player Counts Scraper](https://apify.com/potent_armadillo_rf6/steam-games-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~steam-games-intel-actor`)
  11. [SEC Form D Startup Funding & Private Raises Intel](https://apify.com/potent_armadillo_rf6/sec-form-d-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~sec-form-d-intel-actor`)
  12. [GitHub Trending, Repos & Maintainer Leads Intel](https://apify.com/potent_armadillo_rf6/github-repo-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~github-repo-intel-actor`)
  13. [Y Combinator Startups & Hiring Directory Intel](https://apify.com/potent_armadillo_rf6/yc-companies-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~yc-companies-intel-actor`)
  14. [US Federal Contracts & GovCon Awards Intel](https://apify.com/potent_armadillo_rf6/usaspending-contracts-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~usaspending-contracts-intel-actor`)
  15. [npm & PyPI Package Adoption & Maintainer Intel](https://apify.com/potent_armadillo_rf6/package-registry-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~package-registry-intel-actor`)
- **Public Hub & Repos:**
  - Remote Streamable HTTP MCP: `https://signal-feeds-hub.randy-232.workers.dev/mcp`
  - Local Stdio MCP Server Repo: `https://github.com/randysalars/signal-feeds-mcp`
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
- **Remote Streamable HTTP MCP URL:** `https://signal-feeds-hub.randy-232.workers.dev/mcp`
- **Server Display Name:** `Signal Feeds MCP`
- **Tagline (1-line):** Zero-dependency MCP server and Remote Streamable HTTP MCP endpoint for 15 browserless Apify B2B intelligence Actors and live Signal Feeds Hub drops.
- **Categories / Tags:** `b2b-data`, `web-scraping`, `apify`, `ecommerce`, `hiring`, `app-reviews`, `sec-form-d`, `yc-startups`, `govcon`, `github`, `npm-pypi`, `openapi`
- **Supported Clients:** Claude.ai, Claude Desktop, Cursor (Local & Remote), Windsurf, Gemini CLI, n8n, Zapier
- **Description (Paste into Smithery):**

```text
Signal Feeds MCP provides both a zero-dependency local stdio MCP server and a public Remote Streamable HTTP MCP endpoint (https://signal-feeds-hub.randy-232.workers.dev/mcp) for querying live B2B intelligence datasets and triggering 15 browserless Apify Pay-Per-Event Actors:

1. ecommerce: Shopify and WooCommerce store detection, tech stack (24+ apps), public contacts, social handles, and XML sitemap catalog counts.
2. hiring: Normalized jobs and salary bands across Greenhouse, Lever, Ashby, Workday, SmartRecruiters, and Hacker News Who's Hiring.
3. mobile: Apple App Store and Google Play metadata, top charts, and server-side rating-filtered 1-2 star customer reviews.
4. social: Bluesky AT Protocol profiles, bio emails, feeds, threads, and Hacker News stories/comments.
5. podcasts: Apple Podcasts show metadata, top charts, and RSS host contact emails (itunes:email).
6. gaming: Steam deals, regional pricing, and live concurrent player counts.
7. funding & devtools (Actors #11 & #12): SEC EDGAR Form D startup funding & private raises (sec-form-d-intel-actor) and GitHub rising repositories ranked by starsPerDay with maintainer leads (github-repo-intel-actor).
8. startups, govcon & packages (Actors #13–#15): Y Combinator startups & hiring directory (yc-companies-intel-actor), US Federal GovCon contract awards via USASpending.gov (usaspending-contracts-intel-actor), and npm/PyPI package adoption & maintainer leads (package-registry-intel-actor).

Inventory status: all 15 Apify Actors in this template collection are live on Apify Store. Public sample endpoints and Remote HTTP MCP reads on Signal Feeds Hub (https://signal-feeds-hub.randy-232.workers.dev) require no API key; live Actor execution uses your Apify token.
```

### 1B. MCP.so (`mcp.so`)

- **Title:** `Signal Feeds MCP`
- **GitHub URL:** `https://github.com/randysalars/signal-feeds-mcp`
- **Remote HTTP MCP Endpoint:** `https://signal-feeds-hub.randy-232.workers.dev/mcp`
- **Short Summary:** Zero-dependency local & Remote Streamable HTTP MCP server connecting Claude.ai, Claude Desktop, Cursor, Windsurf, Gemini CLI, and n8n to 15 live browserless Apify B2B intelligence Actors and Signal Feeds Hub JSON/CSV drops.
- **Related Links:**
  - Remote Streamable HTTP MCP: `https://signal-feeds-hub.randy-232.workers.dev/mcp`
  - Portal & Sample Explorer: `https://signal-feeds-hub.randy-232.workers.dev`
  - OpenAPI 3.1 Spec: `https://signal-feeds-hub.randy-232.workers.dev/openapi.json`
  - `/llms.txt`: `https://signal-feeds-hub.randy-232.workers.dev/llms.txt`
  - n8n & Python Starters: `https://github.com/randysalars/apify-n8n-templates`
- **Submission Description:**

```text
Connect AI assistants (Claude.ai, Claude Desktop, Cursor, Windsurf, Gemini CLI) directly to normalized B2B data feeds and 15 fast HTTP-only Apify Actors with zero headless browser overhead via local stdio or Remote Streamable HTTP MCP (POST https://signal-feeds-hub.randy-232.workers.dev/mcp).

Capabilities:
- Read public Signal Feeds Hub catalog, drop freshness timestamps, and live JSON/CSV samples across 11 suites (ecommerce, hiring, mobile, social, podcasts, gaming, funding, devtools, startups, govcon, packages).
- Trigger Apify Pay-Per-Event Actors via REST with server-side filtering before billing (e.g., onlyShopify, onlyWooCommerce, reviewsOnly + maxRating: 2, excludePooledFunds, onlyHiring).
- Covers all 15 live Apify Store Actors (Shopify Store Intel, WooCommerce Store Intel, Greenhouse/Lever/Ashby ATS, Workday/SmartRecruiters ATS, Apple App Store Intel, Google Play Intel, Bluesky Social Intel, Hacker News Intel, Apple Podcasts Intel, Steam Games Intel, SEC Form D Funding Intel #11, GitHub Rising Repos #12, YC Companies Intel #13, USASpending GovCon Intel #14, and Package Registry Intel #15).
```

### 1C. Glama (`glama.ai/mcp/servers`)

- **Repository URL:** `https://github.com/randysalars/signal-feeds-mcp`
- **Remote Streamable HTTP MCP URL:** `https://signal-feeds-hub.randy-232.workers.dev/mcp`
- **Server Name:** `signal-feeds-mcp`
- **Description:**

```text
Zero-dependency local stdio and Remote Streamable HTTP Model Context Protocol server (https://signal-feeds-hub.randy-232.workers.dev/mcp) for 15 live browserless Apify Pay-Per-Event B2B intelligence Actors and the Signal Feeds Hub OpenAPI 3.1 gateway. Exposes normalized schemas across e-commerce store enrichment, 5-platform ATS + HN hiring, iOS/Android app reviews, Bluesky profiles, Apple Podcasts RSS emails, Steam live player counts, SEC Form D startup funding filings (#11), GitHub rising repos & maintainer leads (#12), Y Combinator hiring startups (#13), US Federal GovCon awards (#14), and npm/PyPI package adoption (#15).
```

- **Environment / Auth Notes:**
  - Public hub sample, catalog reads, and Remote HTTP MCP discovery: no authentication required.
  - Full weekly suite downloads: requires `SIGNAL_FEEDS_API_KEY`.
  - Live Apify Actor runs: requires `APIFY_API_TOKEN` (Pay-Per-Event billing on Apify).

### 1D. `awesome-mcp-servers` Pull Request Entry

- **PR Title:** `Add signal-feeds-mcp (B2B e-commerce, ATS hiring, app reviews, social, podcasts, gaming, SEC Form D, YC, GovCon, GitHub, npm/PyPI)`
- **Target Category:** `Aggregators` or `Search & Data Extraction` (match the target repository's active section heading)
- **Markdown Bullet (Paste into README):**

```markdown
- [randysalars/signal-feeds-mcp](https://github.com/randysalars/signal-feeds-mcp) - Zero-dependency local stdio & [Remote Streamable HTTP MCP](https://signal-feeds-hub.randy-232.workers.dev/mcp) server for 15 live browserless Apify B2B intelligence Actors and [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev) JSON/CSV drops across e-commerce, ATS hiring, app reviews, Bluesky/HN, Apple Podcasts, Steam, SEC Form D funding (#11), GitHub rising repos (#12), YC startups (#13), USASpending GovCon (#14), and npm/PyPI packages (#15).
```

- **PR Body:**

```markdown
Adds [randysalars/signal-feeds-mcp](https://github.com/randysalars/signal-feeds-mcp) and its hosted Remote Streamable HTTP MCP endpoint (`https://signal-feeds-hub.randy-232.workers.dev/mcp`):
- Zero external runtime dependencies; compatible with Claude.ai, Claude Desktop, Cursor, Windsurf, Gemini CLI, n8n, and Zapier.
- Wraps Signal Feeds Hub public discovery/sample endpoints (`/mcp`, `/api/v1/catalog`, `/api/v1/drops`, `/api/v1/samples/{suite}`, `/llms.txt`, `/openapi.json`) and 15 live browserless Apify Pay-Per-Event Actors (including WooCommerce, Bluesky, Hacker News, Apple Podcasts, Steam, SEC Form D #11, GitHub Repo Intel #12, YC Companies #13, USASpending GovCon #14, and Package Registry Intel #15).
- Companion 13 n8n workflows and 13 zero-dependency Python starters live at [randysalars/apify-n8n-templates](https://github.com/randysalars/apify-n8n-templates).
```

---

## 2. RapidAPI Hub Listing Copy

- **API Title:** `Signal Feeds Hub — B2B E-Commerce, ATS Hiring & App Review Intelligence`
- **Category:** `Data` / `Business`
- **Base URL:** `https://signal-feeds-hub.randy-232.workers.dev`
- **OpenAPI 3.1 Import URL:** `https://signal-feeds-hub.randy-232.workers.dev/openapi.json`
- **Short Description (163 chars):**

```text
Browserless B2B intelligence API across 11 suites: Shopify/WooCommerce, 5-ATS + HN jobs, reviews, Bluesky, Podcasts, Steam, SEC Form D, YC, GovCon, GitHub, npm/PyPI.
```

- **Long Description (Paste into RapidAPI Overview / Docs):**

```markdown
Signal Feeds Hub is a Cloudflare Workers OpenAPI 3.1 + Remote Streamable HTTP MCP gateway providing normalized JSON and RFC 4180 CSV datasets across 11 B2B intelligence suites, alongside a 15-Actor browserless Apify Pay-Per-Event portfolio (all 15 live on Apify Store, covering WooCommerce, Bluesky, Apple Podcasts, Steam, #11 SEC Form D, #12 GitHub Repo Intel, #13 YC Companies, #14 USASpending GovCon, and #15 Package Registry Intel).

### Normalized Data Suites (11)
- `ecommerce`: Shopify and WooCommerce store detection, 24+ installed marketing/support apps, public contact emails, social links, and XML sitemap catalog counts.
- `hiring`: Normalized job postings, remote flags, and disclosed salary ranges across Greenhouse, Lever, Ashby, Workday, SmartRecruiters, and Hacker News Who's Hiring.
- `mobile`: Apple App Store and Google Play metadata, top charts, keyword rankings, and server-side rating-filtered customer reviews.
- `social`: Bluesky AT Protocol profiles, bio emails, posts, and threads plus Hacker News stories and hiring leads.
- `podcasts`: Apple Podcasts show metadata, top charts, and RSS host contact emails (`itunes:email`).
- `gaming`: Steam featured deals, regional pricing, and live concurrent player counts.
- `funding`: SEC EDGAR Form D startup funding filings, amounts sold/offered, pooled-fund exclusions, and executive/director contacts.
- `devtools`: Rising GitHub repositories ranked by `starsPerDay` with language, topics, and maintainer profile contacts.
- `startups`: Y Combinator directory startups, batches, active hiring flags (`isHiring`), team size, industries, and company websites.
- `govcon`: USASpending.gov federal contract awards, agency/sub-agency breakdowns, NAICS/PSC codes, and recipient UEI leads.
- `packages`: npm and PyPI package adoption metrics, weekly/monthly download velocity, dependents, quality/popularity/maintenance scores, and lead maintainer contacts.

### Key Endpoints
- `POST /mcp`: Remote Streamable HTTP MCP endpoint (JSON-RPC 2.0 with CORS).
- `GET /api/v1/health`: Service status and live/pending Actor counters.
- `GET /api/v1/catalog`: Full 15-Actor inventory and weekly B2B feed plans (`?suite=` and `?status=` filters).
- `GET /api/v1/drops`: Live KV drop metadata and freshness timestamps per suite.
- `GET /api/v1/samples/{suite}`: Up to 5 verbatim sample records per suite in JSON or CSV (`?format=csv`).
- `GET /api/v1/downloads/{suite}?format=json|csv`: Full weekly dataset download (authenticated).
- `POST /api/v1/feeds/{suite}`: Live Actor trigger or `?preview=1` dry-run payload inspection (authenticated via `X-RapidAPI-Proxy-Secret` or `X-API-Key`).

### Self-Serve Apify Store Actors (All 15 Live on Apify Store)
Live on Apify Store:
- Shopify Store Intel: https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2
- Greenhouse, Lever & Ashby ATS Jobs: https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2
- Workday & SmartRecruiters Enterprise ATS: https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2
- Apple App Store Apps, Reviews & Charts: https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2
- Google Play Store Apps, Search & Reviews: https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2
- WooCommerce & WordPress Store Leads & Tech Stack Intel: https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2
- Bluesky Profiles, Author Feeds & Threads Scraper: https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2
- Hacker News Intel: https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2
- Apple Podcasts Shows, Top Charts & RSS Episodes Scraper: https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2
- Steam Games, Pricing, Deals & Live Player Counts Scraper: https://apify.com/potent_armadillo_rf6/steam-games-intel-actor?fpr=wn3iw2
- SEC Form D Startup Funding & Private Raises Intel: https://apify.com/potent_armadillo_rf6/sec-form-d-intel-actor?fpr=wn3iw2
- GitHub Trending, Repos & Maintainer Leads Intel: https://apify.com/potent_armadillo_rf6/github-repo-intel-actor?fpr=wn3iw2
- Y Combinator Startups & Hiring Directory Intel: https://apify.com/potent_armadillo_rf6/yc-companies-intel-actor?fpr=wn3iw2
- US Federal Contracts & GovCon Awards Intel: https://apify.com/potent_armadillo_rf6/usaspending-contracts-intel-actor?fpr=wn3iw2
- npm & PyPI Package Adoption & Maintainer Intel: https://apify.com/potent_armadillo_rf6/package-registry-intel-actor?fpr=wn3iw2

Machine-readable docs & Remote MCP: https://signal-feeds-hub.randy-232.workers.dev/llms.txt, https://signal-feeds-hub.randy-232.workers.dev/openapi.json, and https://signal-feeds-hub.randy-232.workers.dev/mcp.
```

### Suggested RapidAPI Pricing Tiers

Configure exact monthly request caps and hard limits in RapidAPI Provider Dashboard to match upstream Apify Pay-Per-Event run costs:

| Tier | Monthly Price | Intended Access Scope | Suggested Endpoint Policy |
| --- | --- | --- | --- |
| **Basic** | `$0 / mo` | Evaluation, schema verification, and sample inspection | Public `GET /api/v1/health`, `/catalog`, `/drops`, `/samples/{suite}` (up to 5 records/suite), plus `POST /api/v1/feeds/{suite}?preview=1` dry runs |
| **Pro** | `$29 / mo` | Solo developers and small n8n/Python automations | Adds `GET /api/v1/downloads/{suite}` weekly drops + capped monthly `POST /api/v1/feeds/{suite}` live runs |
| **Ultra** | `$79 / mo` | Agencies, RevOps, and recurring multi-suite pipelines | Higher monthly quota for live `POST /api/v1/feeds/{suite}` triggers across all 11 suites + full JSON/CSV weekly drops |
| **Mega** | `$199 / mo` | Production integrations and high-frequency batch runs | High-volume monthly quota, higher burst rate limit, and priority multi-suite sync access |

---

## 3. Developer Community Launch Posts

### 3A. Show HN Draft

**Title:** `Show HN: Browserless Apify + n8n + MCP pipelines for Shopify, ATS jobs, and app reviews`

**Body:**

```text
I built a set of HTTP-only data extraction pipelines that avoid headless browsers for common B2B intelligence sources across 11 suites: e-commerce storefronts, 5 ATS job platforms, mobile app reviews, Bluesky, Hacker News Who's Hiring, Apple Podcasts, Steam, SEC Form D startup filings, rising GitHub repositories, Y Combinator startups, US Federal GovCon contract awards, and npm/PyPI package registries.

Why skip browsers here:
- Shopify `/products.json` and WooCommerce `/wp-json/wc/store/v1/products` increasingly return 403/429. Parsing homepage HTML, JSON-LD Organization schemas, 1-hop contact pages, and `/sitemap.xml` child sitemaps gives reliable catalog counts and app stack detection without Playwright.
- Greenhouse, Lever, Ashby, Workday CXS, SmartRecruiters, Apple App Store feeds, Google Play, Bluesky AT Protocol XRPC, Steam, SEC EDGAR, USASpending.gov, and npm/PyPI all expose public JSON/XML endpoints directly.
- Filtering happens server-side before dataset push (`onlyShopify`, `onlyWooCommerce`, `reviewsOnly` + `maxRating: 2`), so unwanted rows are never billed.

What is live today:
- 13 import-ready n8n workflow JSONs + 13 zero-dependency Python CLI starters (`--dry-run` prints exact REST payloads before spending credits): https://github.com/randysalars/apify-n8n-templates
- Signal Feeds Hub (Cloudflare Workers OpenAPI 3.1 gateway + Remote Streamable HTTP MCP at `/mcp` + live JSON/CSV samples + `/llms.txt`): https://signal-feeds-hub.randy-232.workers.dev
- Zero-dependency local MCP server for Claude Desktop, Cursor, Windsurf, and Gemini CLI: https://github.com/randysalars/signal-feeds-mcp
- Apify inventory: all 15 Actors across these 13 workflows are live on Apify Store today (`woocommerce-store-intel-actor`, `bluesky-social-intel-actor`, `hacker-news-intel-actor`, `apple-podcasts-intel-actor`, `steam-games-intel-actor`, #11 `sec-form-d-intel-actor`, #12 `github-repo-intel-actor`, #13 `yc-companies-intel-actor`, #14 `usaspending-contracts-intel-actor`, and #15 `package-registry-intel-actor` alongside the original 5).

Measured single-batch runs from Apify logs (platform compute, excluding PPE event fees):
- Shopify Store Intel (`KWFN4cjA80eQOdPrq`, 3 stores): 9.2s, $0.000485 compute
- Greenhouse/Lever/Ashby ATS (`VtHX5nbecyIjE82pX`, 3 boards / 15 jobs): 4.3s, $0.000408 compute
- Workday & SmartRecruiters (`dfMm7gOO8SCJdHwsa`, 4 enterprise boards): 8.0s, $0.000502 compute ($0.023 PPE)
- Apple App Store (`ySF8MNNPPrwQcYh4D`, 2 apps + 10 reviews): 3.8s, $0.000374 compute
- Google Play (`CLvzThZaR1KfteqRg`, 2 apps + 10 reviews): 3.5s, $0.000367 compute

Happy to share the n8n Code node schemas or sitemap parsing trade-offs.
```

### 3B. `r/n8n` Post Draft

**Title:** `I built 13 import-ready n8n workflows + zero-dep Python starters + Remote/Local MCP for browserless scraping (Shopify, 5 ATS, App Reviews, Bluesky, HN, Podcasts, Steam, SEC Form D, YC, GovCon, GitHub, npm/PyPI)`

**Body:**

```markdown
Sharing a clean open-source template repo for n8n builders who are tired of maintaining Playwright/Puppeteer containers or brittle CSS selectors:

- **n8n Templates & Python Starters (13 each):** https://github.com/randysalars/apify-n8n-templates
- **Remote Streamable HTTP MCP Endpoint:** https://signal-feeds-hub.randy-232.workers.dev/mcp
- **Live JSON/CSV Samples, OpenAPI 3.1 & `/llms.txt`:** https://signal-feeds-hub.randy-232.workers.dev
- **Local MCP Server (Claude Desktop, Cursor, Windsurf, Gemini CLI):** https://github.com/randysalars/signal-feeds-mcp

Every workflow uses standard n8n `httpHeaderAuth` credentials or `$env.*` webhook placeholders (no hardcoded tokens), includes canvas Sticky Notes explaining node wiring, and pairs 1:1 with a zero-dependency Python CLI starter that supports `--dry-run` and matches the n8n Code node normalization output (verified in unit tests against both Python and Node.js).

### Current Apify Actor Status (All 15 Live on Apify Store)

**Live on Apify Store now:**
1. **Shopify + Klaviyo Lead Enrichment -> Google Sheets:** [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2)
2. **5-Platform Competitor Hiring & Salary Radar -> Slack + Sheets:** [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) + [Workday & SmartRecruiters Enterprise ATS](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2)
3. **iOS & Android 1-2 Star Review Pain-Point Miner -> Slack:** [Apple App Store Intel](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) + [Google Play Intel](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2)
4. **WooCommerce & WordPress Store Leads -> Slack / CRM:** [WooCommerce Store Intel](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2)
5. **Hacker News Who's Hiring Remote Radar -> Slack + Sheets:** [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2)
6. **Bluesky Brand & Bio Email Monitor -> Slack:** [Bluesky Social Intel](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2)
7. **Apple Podcasts Outreach Emails -> Sheets CRM + Slack:** [Apple Podcasts Intel](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2)
8. **Steam Deals (30%+ Off) & Live Player Count (1,000+) -> Slack / Discord:** [Steam Games Intel](https://apify.com/potent_armadillo_rf6/steam-games-intel-actor?fpr=wn3iw2)
9. **SEC Form D Funded Startups -> CRM / Webhook + Sheets:** [SEC Form D Startup Funding & Private Raises Intel](https://apify.com/potent_armadillo_rf6/sec-form-d-intel-actor?fpr=wn3iw2) (#11)
10. **GitHub Rising Repos (`starsPerDay`) & Maintainer Leads -> Slack + CRM:** [GitHub Trending, Repos & Maintainer Leads Intel](https://apify.com/potent_armadillo_rf6/github-repo-intel-actor?fpr=wn3iw2) (#12)
11. **Y Combinator Hiring Startups -> CRM Webhook + Sheets:** [YC Companies Intel](https://apify.com/potent_armadillo_rf6/yc-companies-intel-actor?fpr=wn3iw2) (#13)
12. **US Federal GovCon Awards Radar -> Slack + CRM:** [US Federal Contracts & GovCon Awards Intel](https://apify.com/potent_armadillo_rf6/usaspending-contracts-intel-actor?fpr=wn3iw2) (#14)
13. **npm & PyPI Package Adoption & Maintainer Leads -> Slack + CRM:** [npm & PyPI Package Adoption & Maintainer Intel](https://apify.com/potent_armadillo_rf6/package-registry-intel-actor?fpr=wn3iw2) (#15)

Let me know if you want to see any additional CRM/webhook target nodes added to the workflows.
```

### 3C. `r/webscraping` Technical Benchmark Post

**Title:** `Benchmarking 7 browserless HTTP/JSON/sitemap scraping runs vs headless browsers (Shopify, WooCommerce, Workday/Greenhouse, iOS & Android reviews)`

**Body:**

```markdown
Over the last few builds, I moved 15 data pipelines off headless browsers onto plain HTTP + JSON/XML/sitemap parsers deployed as Pay-Per-Event Apify Actors, fronted by a Cloudflare Workers OpenAPI 3.1 + Remote Streamable HTTP MCP gateway (`https://signal-feeds-hub.randy-232.workers.dev/mcp`) and a zero-dependency local MCP server.

Current status for transparency: **all 15 Apify Actors are live on Apify Store** (including `woocommerce-store-intel-actor`, `bluesky-social-intel-actor`, `hacker-news-intel-actor`, `apple-podcasts-intel-actor`, `steam-games-intel-actor`, #11 `sec-form-d-intel-actor`, #12 `github-repo-intel-actor`, #13 `yc-companies-intel-actor`, #14 `usaspending-contracts-intel-actor`, and #15 `package-registry-intel-actor`). All benchmarks below come directly from recorded Apify run IDs on public targets.

### Architectural Notes (Why No Headless Browser)
1. **E-commerce (`Shopify` / `WooCommerce`):** `/products.json` and `/wp-json/wc/store/v1/products` routinely return HTTP 403/429. Instead of rendering JS, the Actors parse homepage HTML, JSON-LD `Organization` schemas, 1-hop contact URLs (`/contact`, `/contact-us`, `/pages/contact`, `/about`), and `/sitemap.xml` / `/sitemap_index.xml` / `/wp-sitemap.xml` child product sitemaps.
2. **Enterprise ATS (`Workday` / `SmartRecruiters` / `Greenhouse` / `Lever` / `Ashby`):** Queries Workday CXS and public ATS JSON APIs directly, normalizing salary bands and remote flags into one schema.
3. **App Store & Google Play Reviews:** Uses official feeds with server-side `reviewsOnly: true`, `minRating: 1`, and `maxRating: 2` filtering before dataset push so 3-5 star reviews never hit billing.

### Verified Run Benchmarks

| Actor & Status | Run ID | Target Scope | Runtime | Platform Usage / Compute | Observed Output & PPE Notes |
| --- | --- | --- | --- | --- | --- |
| [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) *(Live)* | `KWFN4cjA80eQOdPrq` | `3/3` stores (`gymshark.com`, `allbirds.com`, `ridge.com`) | `9.187s` | `$0.000485` total (`$0.000255` CU) | Extracted emails + sitemap catalog counts (`8,184`, `645`, `2,760`); PPE: `actor-start` (`$0.005`), `store-enriched` (`$0.005`), `contact-page-deep-scan` (`$0.002`) |
| [WooCommerce Store Intel](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) *(Live)* | `qQx1ft7sPqrASJugV` | `3/3` stores (`trufru.com`, `lunchconcept.com`, `brodo.com`) | `6.629s` | `$0.000311` total (`$0.000184` CU) | Unmonetized baseline run; extracted themes, plugins (`Klaviyo`, `Elementor`, `WooPayments`, `Yoast SEO`), catalogs (`117`, `518`) |
| [WooCommerce Store Intel](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) *(Live)* | `iskdnWDqU53VaAucu` | `2/2` stores (`brodo.com`, `trufru.com`) | `4.176s` | `$0.000335` total (`$0.000116` CU) | `$0.019` gross PPE (`1x actor-start`, `2x store-enriched`, `2x contact-page-deep-scan`); product count (`117`) |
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
