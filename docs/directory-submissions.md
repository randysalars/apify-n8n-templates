# Distribution & Marketplace Submission Kit

Ready-to-paste submission packets for MCP directories, RapidAPI Hub, and developer launch channels.

> **Changed on December 26, 2026. Read this before posting anything.**
> - Four Apify Actors were renamed and two were merged into them. Ten other Actors are being unpublished. The old-to-new names are in the [README](../README.md#renamed-and-retired-actors).
> - This kit now covers the 8 Actors that remain. Earlier versions of this file described 15 Actors and 13 workflows. Do not reuse that copy.
> - Any listing that was already submitted from an earlier version of this file still shows old names and old prices and needs to be edited by hand.
> - On December 26, 2026 the Signal Feeds Hub catalog (`/api/v1/catalog`) still listed Actors under their old names. Update the Hub before you post copy that points people to it, and check its suite list at that time. This file does not list Hub suites for that reason.
> - The run benchmarks for the store and job Actors were removed, because they were measured on the old Actors at the old prices. New benchmarks need new runs.

## Canonical Inventory & Links (Verify Before Posting)

- **8 live Apify Store Actors (`?fpr=wn3iw2`):**
  1. [Shopify & WooCommerce Store Checker: Apps, Tech Stack & Emails](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) (`potent_armadillo_rf6~ecommerce-store-checker`): $0.002 per store checked
  2. [Career Site Jobs Scraper: Greenhouse, Lever, Ashby & Workday](https://apify.com/potent_armadillo_rf6/career-site-jobs-scraper?fpr=wn3iw2) (`potent_armadillo_rf6~career-site-jobs-scraper`): $0.002 per job delivered
  3. [Federal Contract Awards & Expiring Contracts (USAspending)](https://apify.com/potent_armadillo_rf6/federal-contracts-expiring-awards?fpr=wn3iw2) (`potent_armadillo_rf6~federal-contracts-expiring-awards`): $0.004 per award delivered
  4. [Y Combinator Companies Scraper: YC Directory, Batches & Hiring](https://apify.com/potent_armadillo_rf6/yc-companies-scraper?fpr=wn3iw2) (`potent_armadillo_rf6~yc-companies-scraper`): $0.001 per company delivered
  5. [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~app-store-intel-actor`)
  6. [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~google-play-intel-actor`)
  7. [Bluesky Profiles, Author Feeds & Threads Scraper](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~bluesky-social-intel-actor`)
  8. [Apple Podcasts Shows, Top Charts & RSS Episodes Scraper](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~apple-podcasts-intel-actor`)
- Actors 1 to 4 also charge $0.00005 for each run started.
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

> **Pre-submit check:** Confirm the `main` branch commit and installation instructions are live on `https://github.com/randysalars/signal-feeds-mcp` before submitting to automated directory indexers (`smithery.ai`, `glama.ai`, `mcp.so`). Version 1.4.0 or later of the local server lists the 8 current Actors.

### 1A. Smithery (`smithery.ai`)

- **Repository URL:** `https://github.com/randysalars/signal-feeds-mcp`
- **Remote Streamable HTTP MCP URL:** `https://signal-feeds-hub.randy-232.workers.dev/mcp`
- **Server Display Name:** `Signal Feeds MCP`
- **Tagline (1-line):** Zero-dependency MCP server for 8 browserless Apify data Actors and Signal Feeds Hub samples.
- **Categories / Tags:** `b2b-data`, `web-scraping`, `apify`, `ecommerce`, `hiring`, `app-reviews`, `yc-startups`, `govcon`, `openapi`
- **Supported Clients:** Claude.ai, Claude Desktop, Cursor (Local & Remote), Windsurf, Gemini CLI, n8n, Zapier
- **Description (Paste into Smithery):**

```text
Signal Feeds MCP is a zero-dependency local stdio MCP server, with a companion Remote Streamable HTTP MCP endpoint (https://signal-feeds-hub.randy-232.workers.dev/mcp), for reading Signal Feeds Hub samples and running 8 browserless Apify Pay-Per-Event Actors:

1. ecommerce-store-checker: Shopify and WooCommerce store platform, apps and tracking pixels, public business emails and phones, social links and sitemap catalog size.
2. career-site-jobs-scraper: open jobs and stated pay ranges from company career sites on Greenhouse, Lever, Ashby, Workday and SmartRecruiters.
3. app-store-intel-actor and google-play-intel-actor: app details, charts and reviews filtered by star rating.
4. bluesky-social-intel-actor: Bluesky profiles, feeds and threads.
5. apple-podcasts-intel-actor: Apple Podcasts shows, top charts and RSS host contact emails.
6. yc-companies-scraper: the Y Combinator company directory by batch, industry, region, team size and hiring status.
7. federal-contracts-expiring-awards: USAspending federal contract awards, and contracts whose end date is near.

All 8 Actors are live on Apify Store. Reading Hub samples needs no API key. Running an Actor uses your own Apify token.
```

### 1B. MCP.so (`mcp.so`)

- **Title:** `Signal Feeds MCP`
- **GitHub URL:** `https://github.com/randysalars/signal-feeds-mcp`
- **Remote HTTP MCP Endpoint:** `https://signal-feeds-hub.randy-232.workers.dev/mcp`
- **Short Summary:** Zero-dependency local and Remote Streamable HTTP MCP server connecting Claude.ai, Claude Desktop, Cursor, Windsurf, Gemini CLI, and n8n to 8 live browserless Apify data Actors and Signal Feeds Hub JSON/CSV samples.
- **Related Links:**
  - Remote Streamable HTTP MCP: `https://signal-feeds-hub.randy-232.workers.dev/mcp`
  - Portal & Sample Explorer: `https://signal-feeds-hub.randy-232.workers.dev`
  - OpenAPI 3.1 Spec: `https://signal-feeds-hub.randy-232.workers.dev/openapi.json`
  - `/llms.txt`: `https://signal-feeds-hub.randy-232.workers.dev/llms.txt`
  - n8n & Python Starters: `https://github.com/randysalars/apify-n8n-templates`
- **Submission Description:**

```text
Connect AI assistants (Claude.ai, Claude Desktop, Cursor, Windsurf, Gemini CLI) to 8 fast HTTP-only Apify Actors, with no headless browser, over local stdio or Remote Streamable HTTP MCP (POST https://signal-feeds-hub.randy-232.workers.dev/mcp).

Capabilities:
- Read the public Signal Feeds Hub catalog, drop freshness timestamps, and live JSON/CSV samples.
- Run Apify Pay-Per-Event Actors with filters applied before billing (for example onlyPlatform, reviewsOnly + maxRating: 2, onlyHiring).
- Covers 8 live Apify Store Actors: Shopify & WooCommerce Store Checker, Career Site Jobs Scraper (Greenhouse, Lever, Ashby, Workday, SmartRecruiters), Apple App Store, Google Play, Bluesky, Apple Podcasts, Y Combinator Companies Scraper, and Federal Contract Awards & Expiring Contracts.
```

### 1C. Glama (`glama.ai/mcp/servers`)

- **Repository URL:** `https://github.com/randysalars/signal-feeds-mcp`
- **Remote Streamable HTTP MCP URL:** `https://signal-feeds-hub.randy-232.workers.dev/mcp`
- **Server Name:** `signal-feeds-mcp`
- **Description:**

```text
Zero-dependency local stdio and Remote Streamable HTTP Model Context Protocol server (https://signal-feeds-hub.randy-232.workers.dev/mcp) for 8 live browserless Apify Pay-Per-Event Actors and the Signal Feeds Hub OpenAPI 3.1 gateway: store checks for Shopify and WooCommerce, jobs from 5 career-site systems, iOS and Android reviews, Bluesky, Apple Podcasts, Y Combinator companies, and US federal contract awards.
```

- **Environment / Auth Notes:**
  - Public hub sample, catalog reads, and Remote HTTP MCP discovery: no authentication required.
  - Full weekly suite downloads: requires `SIGNAL_FEEDS_API_KEY`.
  - Live Apify Actor runs: requires `APIFY_API_TOKEN` (Pay-Per-Event billing on Apify).

### 1D. `awesome-mcp-servers` Pull Request Entry

- **PR Title:** `Add signal-feeds-mcp (store checks, career-site jobs, app reviews, Bluesky, podcasts, YC, federal contracts)`
- **Target Category:** `Aggregators` or `Search & Data Extraction` (match the target repository's active section heading)
- **Markdown Bullet (Paste into README):**

```markdown
- [randysalars/signal-feeds-mcp](https://github.com/randysalars/signal-feeds-mcp) - Zero-dependency local stdio & [Remote Streamable HTTP MCP](https://signal-feeds-hub.randy-232.workers.dev/mcp) server for 8 live browserless Apify data Actors and [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev) samples.
```

- **PR Body:**

```markdown
Adds [randysalars/signal-feeds-mcp](https://github.com/randysalars/signal-feeds-mcp) and its hosted Remote Streamable HTTP MCP endpoint (`https://signal-feeds-hub.randy-232.workers.dev/mcp`):
- Zero external runtime dependencies; compatible with Claude.ai, Claude Desktop, Cursor, Windsurf, Gemini CLI, n8n, and Zapier.
- Wraps Signal Feeds Hub public discovery/sample endpoints (`/mcp`, `/api/v1/catalog`, `/api/v1/drops`, `/api/v1/samples/{suite}`, `/llms.txt`, `/openapi.json`) and 8 live browserless Apify Pay-Per-Event Actors.
- Companion 8 n8n workflows and 8 zero-dependency Python starters live at [randysalars/apify-n8n-templates](https://github.com/randysalars/apify-n8n-templates).
```

---

## 2. RapidAPI Hub Listing Copy

> Hold this section until the Signal Feeds Hub catalog shows the current Actor names. The suite list and Actor count in the listing have to match what the Hub serves on the day you post.

- **API Title:** `Signal Feeds Hub — B2B E-Commerce, ATS Hiring & App Review Intelligence`
- **Category:** `Data` / `Business`
- **Base URL:** `https://signal-feeds-hub.randy-232.workers.dev`
- **OpenAPI 3.1 Import URL:** `https://signal-feeds-hub.randy-232.workers.dev/openapi.json`

### Key Endpoints
- `POST /mcp`: Remote Streamable HTTP MCP endpoint (JSON-RPC 2.0 with CORS).
- `GET /api/v1/health`: Service status and live/pending Actor counters.
- `GET /api/v1/catalog`: Actor inventory and weekly B2B feed plans (`?suite=` and `?status=` filters).
- `GET /api/v1/drops`: Live KV drop metadata and freshness timestamps per suite.
- `GET /api/v1/samples/{suite}`: Up to 5 verbatim sample records per suite in JSON or CSV (`?format=csv`).
- `GET /api/v1/downloads/{suite}?format=json|csv`: Full weekly dataset download (authenticated).
- `POST /api/v1/feeds/{suite}`: Live Actor trigger or `?preview=1` dry-run payload inspection (authenticated via `X-RapidAPI-Proxy-Secret` or `X-API-Key`).

### Self-Serve Apify Store Actors (8 Live on Apify Store)

Use the list under "Canonical Inventory & Links" above.

### Suggested RapidAPI Pricing Tiers

Configure exact monthly request caps and hard limits in RapidAPI Provider Dashboard to match upstream Apify Pay-Per-Event run costs:

| Tier | Monthly Price | Intended Access Scope | Suggested Endpoint Policy |
| --- | --- | --- | --- |
| **Basic** | `$0 / mo` | Evaluation, schema verification, and sample inspection | Public `GET /api/v1/health`, `/catalog`, `/drops`, `/samples/{suite}` (up to 5 records/suite), plus `POST /api/v1/feeds/{suite}?preview=1` dry runs |
| **Pro** | `$29 / mo` | Solo developers and small n8n/Python automations | Adds `GET /api/v1/downloads/{suite}` weekly drops + capped monthly `POST /api/v1/feeds/{suite}` live runs |
| **Ultra** | `$79 / mo` | Agencies, RevOps, and recurring multi-suite pipelines | Higher monthly quota for live `POST /api/v1/feeds/{suite}` triggers + full JSON/CSV weekly drops |
| **Mega** | `$199 / mo` | Production integrations and high-frequency batch runs | High-volume monthly quota, higher burst rate limit, and priority multi-suite sync access |

---

## 3. Developer Community Launch Posts

### 3A. Show HN Draft

**Title:** `Show HN: Browserless Apify + n8n + MCP pipelines for Shopify, ATS jobs, and app reviews`

**Body:**

```text
I built a set of HTTP-only data pipelines that avoid headless browsers for common B2B data sources: e-commerce storefronts, 5 career-site job systems, mobile app reviews, Bluesky, Apple Podcasts, the Y Combinator directory, and US federal contract awards.

Why skip browsers here:
- Shopify `/products.json` and WooCommerce `/wp-json/wc/store/v1/products` often return 403/429. Reading the home page, one contact or about page, and the public sitemap gives the platform, apps, contact details and catalog size without a browser.
- Greenhouse, Lever, Ashby, Workday, SmartRecruiters, the App Store, Google Play, Bluesky and USAspending.gov all expose public JSON or XML directly.
- Filtering happens before rows are charged (`onlyPlatform`, `reviewsOnly` + `maxRating: 2`, `onlyHiring`), so rows you do not want are not billed.

What is live today:
- 8 import-ready n8n workflow JSONs + 8 zero-dependency Python CLI starters (`--dry-run` prints exact REST payloads before spending credits): https://github.com/randysalars/apify-n8n-templates
- Zero-dependency local MCP server for Claude Desktop, Cursor, Windsurf, and Gemini CLI: https://github.com/randysalars/signal-feeds-mcp
- 8 Actors live on Apify Store: ecommerce-store-checker, career-site-jobs-scraper, app-store-intel-actor, google-play-intel-actor, bluesky-social-intel-actor, apple-podcasts-intel-actor, yc-companies-scraper, federal-contracts-expiring-awards.

Prices for the four newest: $0.002 per store checked, $0.002 per job, $0.001 per YC company, $0.004 per federal award, each plus $0.00005 per run start.

Happy to share the n8n Code node schemas or sitemap parsing trade-offs.
```

### 3B. `r/n8n` Post Draft

**Title:** `I built 8 import-ready n8n workflows + zero-dep Python starters + a local MCP server for browserless scraping (Shopify/WooCommerce, 5 ATS, App Reviews, Bluesky, Podcasts, YC, Federal Contracts)`

**Body:**

```markdown
Sharing a clean open-source template repo for n8n builders who are tired of maintaining Playwright/Puppeteer containers or brittle CSS selectors:

- **n8n Templates & Python Starters (8 each):** https://github.com/randysalars/apify-n8n-templates
- **Local MCP Server (Claude Desktop, Cursor, Windsurf, Gemini CLI):** https://github.com/randysalars/signal-feeds-mcp

Every workflow uses standard n8n `httpHeaderAuth` credentials or `$env.*` webhook placeholders (no hardcoded tokens), includes canvas Sticky Notes explaining node wiring, and pairs with a zero-dependency Python CLI starter that supports `--dry-run`.

### The 8 workflows (all Actors live on Apify Store)

1. **Shopify + Klaviyo Lead Enrichment -> Google Sheets:** [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2)
2. **5-Platform Competitor Hiring & Salary Radar -> Slack + Sheets:** [Career Site Jobs Scraper](https://apify.com/potent_armadillo_rf6/career-site-jobs-scraper?fpr=wn3iw2) (Greenhouse, Lever, Ashby, Workday, SmartRecruiters in one run)
3. **iOS & Android 1-2 Star Review Pain-Point Miner -> Slack:** [Apple App Store Intel](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) + [Google Play Intel](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2)
4. **WooCommerce & WordPress Store Leads -> Slack / CRM:** [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) with `onlyPlatform: "WooCommerce"`
5. **Bluesky Brand & Bio Email Monitor -> Slack:** [Bluesky Social Intel](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2)
6. **Apple Podcasts Outreach Emails -> Sheets CRM + Slack:** [Apple Podcasts Intel](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2)
7. **Y Combinator Hiring Startups -> CRM Webhook + Sheets:** [Y Combinator Companies Scraper](https://apify.com/potent_armadillo_rf6/yc-companies-scraper?fpr=wn3iw2)
8. **US Federal Contract Awards Radar -> Slack + CRM:** [Federal Contract Awards & Expiring Contracts](https://apify.com/potent_armadillo_rf6/federal-contracts-expiring-awards?fpr=wn3iw2)

Let me know if you want to see any additional CRM/webhook target nodes added to the workflows.
```

### 3C. `r/webscraping` Technical Post

**Title:** `Browserless HTTP/JSON/sitemap scraping instead of headless browsers (Shopify, WooCommerce, Workday/Greenhouse, iOS & Android reviews)`

**Body:**

```markdown
Over the last few builds, I moved 8 data pipelines off headless browsers onto plain HTTP + JSON/XML/sitemap parsers deployed as Pay-Per-Event Apify Actors, with a zero-dependency local MCP server in front of them. All 8 Actors are live on Apify Store.

### Architectural Notes (Why No Headless Browser)
1. **E-commerce (`Shopify` / `WooCommerce`):** `/products.json` and `/wp-json/wc/store/v1/products` often return HTTP 403/429. Instead of rendering JS, one Actor reads the home page, the store's contact or about page when the home page shows no email or phone, and the public sitemap for catalog size.
2. **Career sites (`Greenhouse` / `Lever` / `Ashby` / `Workday` / `SmartRecruiters`):** One Actor reads each company's public job feed and returns pay ranges and remote flags in one schema.
3. **App Store & Google Play Reviews:** Uses official feeds with `reviewsOnly: true`, `minRating: 1`, and `maxRating: 2` applied before rows are saved, so 3-5 star reviews are never billed.

### Measured Runs (Actors that did not change)

| Actor | Run ID | Target Scope | Runtime | Platform Usage | PPE Notes |
| --- | --- | --- | --- | --- | --- |
| [Apple App Store Intel](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) | `ySF8MNNPPrwQcYh4D` | `2` apps + `10` reviews (`12` items, `reviewsOnly: false`) | `3.765s` | `$0.000374` total | `$0.005` start + `$0.002/app` + `$0.0005/review` |
| [Google Play Intel](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) | `CLvzThZaR1KfteqRg` | `2` apps + `10` reviews (`12` items, `reviewsOnly: false`) | `3.454s` | `$0.000367` total | `$0.005` start + `$0.002/app` + `$0.0005/review` |

Runs of the store checker and the career-site jobs Actor have not been measured again since they were reworked on December 26, 2026. Add them here after new runs.

### Links to Code
- **n8n Workflows & Zero-Dep Python Starters (`--dry-run`):** https://github.com/randysalars/apify-n8n-templates
- **Zero-Dependency MCP Server:** https://github.com/randysalars/signal-feeds-mcp

Happy to compare notes on sitemap parsing, Workday paging, or AT Protocol extraction.
```
