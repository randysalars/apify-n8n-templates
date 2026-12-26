# Apify n8n Workflow Templates & Python Starter Kits

Import-ready **8 n8n workflow templates**, **8 zero-dependency Python starters**, and **developer tutorials** powered by **8 fast, browserless, Pay-Per-Event Apify Actors** (all 8 live on Apify Store).

No fragile selectors, no proxy headaches, and filtering before billing.

> **Changed on December 26, 2026.** Four Actors were renamed, two were merged into them, and ten are being unpublished. Workflows and starters that used an unpublished Actor moved to [`retired/`](retired/README.md). See [Renamed and retired Actors](#renamed-and-retired-actors).

> **Live Sample Explorer, Remote HTTP MCP, OpenAPI 3.1 Gateway & `/llms.txt`**
> Want to preview real JSON/CSV outputs, connect an AI agent, wire a REST client, or skip running scrapers altogether?
> - **Remote Streamable HTTP MCP:** [https://signal-feeds-hub.randy-232.workers.dev/mcp](https://signal-feeds-hub.randy-232.workers.dev/mcp) (Claude.ai, Cursor Remote, n8n, Zapier, Smithery — JSON-RPC 2.0 over `POST /mcp`)
> - **Live Portal & Sample Explorer:** [https://signal-feeds-hub.randy-232.workers.dev](https://signal-feeds-hub.randy-232.workers.dev) (explore live JSON/CSV samples & subscribe to weekly B2B data feeds)
> - **Zero-Dependency Local MCP Server:** [https://github.com/randysalars/signal-feeds-mcp](https://github.com/randysalars/signal-feeds-mcp) (for Claude Desktop, Cursor, Windsurf, and Gemini CLI)
> - **OpenAPI 3.1 Spec & `/llms.txt`:** [https://signal-feeds-hub.randy-232.workers.dev/openapi.json](https://signal-feeds-hub.randy-232.workers.dev/openapi.json) · [https://signal-feeds-hub.randy-232.workers.dev/llms.txt](https://signal-feeds-hub.randy-232.workers.dev/llms.txt)

## Quickstart Matrix (8 Workflows & 8 Python Starters)

File numbers are kept from before the change, so some numbers are skipped.

| Use Case | Apify Actor(s) | n8n Workflow JSON | Python Starter (Zero Deps) |
| --- | --- | --- | --- |
| **Shopify + Klaviyo Lead Enrichment** | [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) | [`01-shopify-klaviyo-lead-enrichment-sheets.json`](workflows/01-shopify-klaviyo-lead-enrichment-sheets.json) | [`enrich_shopify_leads.py`](starters/python/enrich_shopify_leads.py) |
| **5-Platform Competitor Hiring & Salary Radar** | [Career Site Jobs Scraper](https://apify.com/potent_armadillo_rf6/career-site-jobs-scraper?fpr=wn3iw2) | [`02-daily-competitor-ats-hiring-salary-radar-slack.json`](workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json) | [`track_competitor_hiring.py`](starters/python/track_competitor_hiring.py) |
| **iOS & Android 1-2 Star Review Pain-Point Miner** | [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) + [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) | [`03-ios-android-competitor-1star-review-painpoint-miner.json`](workflows/03-ios-android-competitor-1star-review-painpoint-miner.json) | [`mine_app_review_painpoints.py`](starters/python/mine_app_review_painpoints.py) |
| **WooCommerce & WordPress Store Leads -> Slack / CRM** | [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) | [`04-woocommerce-wordpress-store-leads-crm.json`](workflows/04-woocommerce-wordpress-store-leads-crm.json) | [`woocommerce_store_leads.py`](starters/python/woocommerce_store_leads.py) |
| **Bluesky Social Brand & Bio Email Monitor** | [Bluesky Profiles, Author Feeds & Threads Scraper](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2) | [`06-bluesky-social-brand-monitor.json`](workflows/06-bluesky-social-brand-monitor.json) | [`bluesky_social_monitor.py`](starters/python/bluesky_social_monitor.py) |
| **Apple Podcasts Host Outreach Emails -> CRM & Slack** | [Apple Podcasts Shows, Top Charts & RSS Episodes Scraper](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2) | [`07-apple-podcasts-outreach-emails-crm.json`](workflows/07-apple-podcasts-outreach-emails-crm.json) | [`apple_podcasts_outreach.py`](starters/python/apple_podcasts_outreach.py) |
| **Y Combinator Hiring Startups -> CRM & Sheets** | [Y Combinator Companies Scraper](https://apify.com/potent_armadillo_rf6/yc-companies-scraper?fpr=wn3iw2) | [`11-yc-startups-hiring-leads-crm.json`](workflows/11-yc-startups-hiring-leads-crm.json) | [`yc_startups_leads.py`](starters/python/yc_startups_leads.py) |
| **US Federal Contract Awards Radar -> Slack & CRM** | [Federal Contract Awards & Expiring Contracts](https://apify.com/potent_armadillo_rf6/federal-contracts-expiring-awards?fpr=wn3iw2) | [`12-usaspending-govcon-awards-radar.json`](workflows/12-usaspending-govcon-awards-radar.json) | [`usaspending_govcon_radar.py`](starters/python/usaspending_govcon_radar.py) |

## All 8 Apify Actors (All Live on Apify Store)

| Actor | Run name for the API | Price |
| --- | --- | --- |
| [Shopify & WooCommerce Store Checker: Apps, Tech Stack & Emails](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) | `potent_armadillo_rf6~ecommerce-store-checker` | $0.002 per store checked + $0.00005 per run start |
| [Career Site Jobs Scraper: Greenhouse, Lever, Ashby & Workday](https://apify.com/potent_armadillo_rf6/career-site-jobs-scraper?fpr=wn3iw2) | `potent_armadillo_rf6~career-site-jobs-scraper` | $0.002 per job delivered + $0.00005 per run start |
| [Federal Contract Awards & Expiring Contracts (USAspending)](https://apify.com/potent_armadillo_rf6/federal-contracts-expiring-awards?fpr=wn3iw2) | `potent_armadillo_rf6~federal-contracts-expiring-awards` | $0.004 per award delivered + $0.00005 per run start |
| [Y Combinator Companies Scraper: YC Directory, Batches & Hiring](https://apify.com/potent_armadillo_rf6/yc-companies-scraper?fpr=wn3iw2) | `potent_armadillo_rf6~yc-companies-scraper` | $0.001 per company delivered + $0.00005 per run start |
| [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) | `potent_armadillo_rf6~app-store-intel-actor` | See the Actor's page |
| [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) | `potent_armadillo_rf6~google-play-intel-actor` | See the Actor's page |
| [Bluesky Profiles, Author Feeds & Threads Scraper](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2) | `potent_armadillo_rf6~bluesky-social-intel-actor` | See the Actor's page |
| [Apple Podcasts Shows, Top Charts & RSS Episodes Scraper](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2) | `potent_armadillo_rf6~apple-podcasts-intel-actor` | See the Actor's page |

## Renamed and Retired Actors

Changed on December 26, 2026.

| Old name | Now | What changed for you |
| --- | --- | --- |
| `ats-jobs-intel-actor` | `career-site-jobs-scraper` | New name. |
| `workday-smartrecruiters-ats-actor` | merged into `career-site-jobs-scraper` | Put Workday career site URLs and `smartrecruiters:CompanyName` in `companies`. `workdayUrls`, `smartrecruitersCompanies` and `includeDetails` are gone; `includeDescription` fills in pay on those boards. |
| `shopify-store-intel-actor` | `ecommerce-store-checker` | `onlyShopify: true` is now `onlyPlatform: "Shopify"`. `checkProductsJson` is now `checkProductSample`. |
| `woocommerce-store-intel-actor` | merged into `ecommerce-store-checker` | `onlyWooCommerce: true` is now `onlyPlatform: "WooCommerce"`. Output field `installedPlugins` is now `installedApps`, and `estimatedCategoryCount` is now `estimatedCollectionCount`. `checkWpJson` and `checkStoreApiProducts` are gone. |
| `usaspending-contracts-intel-actor` | `federal-contracts-expiring-awards` | New name. `mode: "awards"` (the default) works as before; `mode: "expiring"` is new. |
| `yc-companies-intel-actor` | `yc-companies-scraper` | New name. New `dataset` field (`hiring`, `all`, `top`, `nonprofit`). |

If you imported workflow 01, 02, 04, 11 or 12 before this date, import it again or change the Actor name and inputs by hand. The old names stop working.

Ten Actors are being unpublished and have no replacement: `hacker-news-intel-actor`, `github-repo-intel-actor`, `sec-form-d-intel-actor`, `sec-8k-filings-intel-actor`, `steam-games-intel-actor`, `package-registry-intel-actor`, `clinicaltrials-intel-actor`, `federal-register-intel-actor`, `openfda-recalls-intel-actor` and `wp-plugins-intel-actor`. The five workflows and five starters that called them are in [`retired/`](retired/README.md) for reference only. They no longer run.

---

## Option A: Import into n8n (Recommended)

1. Open your n8n workspace and select **Import from File** (or paste the JSON contents of any file in `workflows/`).
2. Create an **HTTP Header Auth** credential in n8n:
   - **Name:** `Authorization`
   - **Value:** `Bearer YOUR_APIFY_API_TOKEN`
   *(Alternatively, set `APIFY_TOKEN` in your n8n environment and use header `Authorization: =Bearer {{ $env.APIFY_TOKEN }}`.)*
3. Replace placeholder IDs inside the Sheets / Slack nodes (and set optional webhook env vars for Workflows 11 and 12):
   - `REPLACE_WITH_GOOGLE_SHEET_ID`
   - `REPLACE_WITH_SLACK_CHANNEL_ID`
   - `YC_CRM_WEBHOOK_URL` / `YC_CRM_WEBHOOK_SECRET` (Workflow 11) and `GOVCON_CRM_WEBHOOK_URL` / `GOVCON_CRM_WEBHOOK_SECRET` (Workflow 12)
4. Read the Sticky Notes inside each workflow canvas for tab names, filtering rules, CRM / Discord payload mapping, and optional LLM prompt wiring.

---

## Option B: Run the Zero-Dependency Python Starters

Each script in `starters/python/` uses only the Python 3 standard library (`urllib.request`, `csv`, `json`) and supports `--dry-run` so you can inspect exact Apify REST endpoints and JSON payloads without spending credits.

### Preview Endpoints & Payloads (`--dry-run`)

```bash
python3 starters/python/enrich_shopify_leads.py --dry-run
python3 starters/python/track_competitor_hiring.py --dry-run
python3 starters/python/mine_app_review_painpoints.py --dry-run
python3 starters/python/woocommerce_store_leads.py --dry-run
python3 starters/python/bluesky_social_monitor.py --dry-run
python3 starters/python/apple_podcasts_outreach.py --dry-run
python3 starters/python/yc_startups_leads.py --dry-run
python3 starters/python/usaspending_govcon_radar.py --dry-run
```

### Run Live with `APIFY_TOKEN`

> **Environment Variable Reference:**
> - `APIFY_TOKEN`: Required by all 8 Python starters (`starters/python/*.py`) and optional n8n `={{ $env.APIFY_TOKEN }}` HTTP Header Auth expressions.
> - `APIFY_API_TOKEN`: Used by the companion [`signal-feeds-mcp`](https://github.com/randysalars/signal-feeds-mcp) server for live Apify Pay-Per-Event Actor runs (matching `docs/directory-submissions.md`).
> - `SIGNAL_FEEDS_API_KEY`: Used by `signal-feeds-mcp` and [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev) (`X-API-Key`) for full weekly suite dataset downloads and authenticated triggers (public catalog, `/drops`, `/samples/{suite}`, and Remote HTTP MCP discovery require no key).
> - `YC_CRM_WEBHOOK_URL` / `YC_CRM_WEBHOOK_SECRET` (Workflow 11) and `GOVCON_CRM_WEBHOOK_URL` / `GOVCON_CRM_WEBHOOK_SECRET` (Workflow 12): Optional n8n environment variables for forwarding `crmPayload` objects to external webhooks.

```bash
export APIFY_TOKEN="your_apify_api_token"

# 1. Enrich Shopify domains and export qualified leads to CSV
python3 starters/python/enrich_shopify_leads.py \
  --stores allbirds.com gymshark.com ridge.com \
  --output shopify_leads.csv

# 2. Track competitor hiring & salary ranges across 5 ATS platforms (one Actor run)
python3 starters/python/track_competitor_hiring.py \
  --companies stripe openai linear \
  --workday-urls https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite \
  --smartrecruiters BoschGroup \
  --keywords AI Engineer \
  --format json --output hiring_radar.json

# 3. Mine 1-2 star iOS & Android reviews for pain points
python3 starters/python/mine_app_review_painpoints.py \
  --ios-apps 389801252 6448311069 \
  --android-apps com.whatsapp com.openai.chatgpt \
  --max-rating 2 --max-reviews 50 \
  --output painpoints.csv

# 4. Enrich WooCommerce & WordPress domains and export qualified leads to CSV
python3 starters/python/woocommerce_store_leads.py \
  --stores trufru.com www.brodo.com lunchconcept.com \
  --output woocommerce_leads.csv

# 5. Monitor Bluesky handles for high-engagement posts and bio email leads
python3 starters/python/bluesky_social_monitor.py \
  --handles bsky.app safety.bsky.app \
  --min-likes 10 \
  --output bluesky_monitor_results.csv

# 6. Extract Apple Podcasts top chart shows with RSS ownerEmail for outreach
python3 starters/python/apple_podcasts_outreach.py \
  --country us --top-charts-limit 25 \
  --output apple_podcasts_outreach.csv

# 7. Pull hiring Y Combinator B2B startups (5-250 team size) to CSV
python3 starters/python/yc_startups_leads.py \
  --industries B2B --statuses Active \
  --min-team-size 5 --max-team-size 250 \
  --output yc_startups_leads.csv

# 8. Track recent US Federal GovCon contract awards ($100K+ IT/Cyber NAICS)
python3 starters/python/usaspending_govcon_radar.py \
  --keywords cloud cybersecurity ai software \
  --naics-codes 541511 541512 541519 \
  --lookback-days 14 --min-award-amount 100000 \
  --output usaspending_govcon_awards.csv
```

---

## Developer Tutorials (`docs/tutorials/`)

Ready-to-publish tutorial drafts:

1. [`docs/tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md`](docs/tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md): Enrich Shopify and WooCommerce store leads with one Actor and no headless browsers.
2. [`docs/tutorials/02-multi-ats-hiring-radar-greenhouse-workday.md`](docs/tutorials/02-multi-ats-hiring-radar-greenhouse-workday.md): Multi-ATS hiring radar across Greenhouse, Lever, Ashby, Workday, and SmartRecruiters.
3. [`docs/tutorials/03-ios-android-low-rating-review-mining.md`](docs/tutorials/03-ios-android-low-rating-review-mining.md): Mine 1-star and 2-star iOS and Android reviews with server-side rating filtering.

---

## Affiliate Link Injector (`scripts/apply_affiliate.py`)

If you are sharing or republishing these templates with an Apify partner code, inject or update `?fpr=<CODE>` idempotently across `README.md`, `workflows/*.json`, `starters/python/*.py`, and `docs/**/*.md`:

```bash
# Preview changes without modifying files
python3 scripts/apply_affiliate.py --code YOUR_CODE --dry-run

# Apply or update ?fpr=YOUR_CODE across README, workflows, starters, and docs
python3 scripts/apply_affiliate.py --code YOUR_CODE

# Verify all links have ?fpr=YOUR_CODE (exits 1 if out of sync)
python3 scripts/apply_affiliate.py --code YOUR_CODE --check

# Remove ?fpr=... parameters cleanly
python3 scripts/apply_affiliate.py --remove
```

---

## Community Publishing Kit

- **n8n Templates & Launch Drafts:** Ready-to-paste titles, SEO descriptions, setup checklists, and Dev.to / Reddit posts for submitting all 8 workflows (covering all 8 Apify Actors) to `n8n.io/workflows` live in [`docs/n8n-community-listings.md`](docs/n8n-community-listings.md).
- **MCP Directories, RapidAPI Hub & Developer Channels:** Ready-to-submit packets for `smithery.ai`, `mcp.so`, `glama.ai`, `awesome-mcp-servers`, RapidAPI Hub, Show HN, `r/n8n`, and `r/webscraping` live in [`docs/directory-submissions.md`](docs/directory-submissions.md).
- **Reliability Audit & Monetization Guide:** Deterministic triggers, retry/idempotency, PPE cost caps, hosted Signal Feeds conversion, and `scripts/audit_workflow_reliability.py` usage live in [`docs/reliability-and-monetization-guide.md`](docs/reliability-and-monetization-guide.md).

---

## Local Verification & Tests

```bash
python3 -m py_compile starters/python/*.py scripts/*.py tests/*.py
python3 scripts/apply_affiliate.py --code wn3iw2 --check
python3 -m unittest discover -s tests -v
```
