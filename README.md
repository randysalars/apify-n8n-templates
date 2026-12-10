# Apify n8n Workflow Templates & Python Starter Kits

Production-ready, import-ready **13 n8n workflow templates**, **13 zero-dependency Python starters**, and **proof-first developer tutorials** powered by **15 fast, browserless, Pay-Per-Event Apify Actors** (5 live on Apify Store + 10 deployed & PPE-monetized, pending Apify Store publication).

No fragile selectors, no proxy headaches, and server-side filtering before billing.

> **Live Sample Explorer, Remote HTTP MCP, OpenAPI 3.1 Gateway & `/llms.txt`**
> Want to preview real JSON/CSV outputs, connect an AI agent, wire a REST client, or skip running scrapers altogether?
> - **Remote Streamable HTTP MCP:** [https://signal-feeds-hub.randy-232.workers.dev/mcp](https://signal-feeds-hub.randy-232.workers.dev/mcp) (Claude.ai, Cursor Remote, n8n, Zapier, Smithery — JSON-RPC 2.0 over `POST /mcp`)
> - **Live Portal & Sample Explorer:** [https://signal-feeds-hub.randy-232.workers.dev](https://signal-feeds-hub.randy-232.workers.dev) (explore live JSON/CSV samples & subscribe to weekly B2B data feeds)
> - **Zero-Dependency Local MCP Server:** [https://github.com/randysalars/signal-feeds-mcp](https://github.com/randysalars/signal-feeds-mcp) (for Claude Desktop, Cursor, Windsurf, and Gemini CLI)
> - **OpenAPI 3.1 Spec & `/llms.txt`:** [https://signal-feeds-hub.randy-232.workers.dev/openapi.json](https://signal-feeds-hub.randy-232.workers.dev/openapi.json) · [https://signal-feeds-hub.randy-232.workers.dev/llms.txt](https://signal-feeds-hub.randy-232.workers.dev/llms.txt)

## Quickstart Matrix (13 Workflows & 13 Python Starters)

| Use Case | Apify Actor(s) | n8n Workflow JSON | Python Starter (Zero Deps) |
| --- | --- | --- | --- |
| **Shopify + Klaviyo Lead Enrichment** | [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) | [`01-shopify-klaviyo-lead-enrichment-sheets.json`](workflows/01-shopify-klaviyo-lead-enrichment-sheets.json) | [`enrich_shopify_leads.py`](starters/python/enrich_shopify_leads.py) |
| **5-Platform Competitor Hiring & Salary Radar** | [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) + [Workday & SmartRecruiters Enterprise ATS Jobs](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) | [`02-daily-competitor-ats-hiring-salary-radar-slack.json`](workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json) | [`track_competitor_hiring.py`](starters/python/track_competitor_hiring.py) |
| **iOS & Android 1-2 Star Review Pain-Point Miner** | [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) + [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) | [`03-ios-android-competitor-1star-review-painpoint-miner.json`](workflows/03-ios-android-competitor-1star-review-painpoint-miner.json) | [`mine_app_review_painpoints.py`](starters/python/mine_app_review_painpoints.py) |
| **WooCommerce & WordPress Store Leads -> Slack / CRM** | WooCommerce & WordPress Store Leads & Tech Stack Intel (`potent_armadillo_rf6/woocommerce-store-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`04-woocommerce-wordpress-store-leads-crm.json`](workflows/04-woocommerce-wordpress-store-leads-crm.json) | [`woocommerce_store_leads.py`](starters/python/woocommerce_store_leads.py) |
| **Hacker News Who's Hiring Remote Tech Radar** | Hacker News Intel (`potent_armadillo_rf6/hacker-news-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`05-hacker-news-whos-hiring-radar.json`](workflows/05-hacker-news-whos-hiring-radar.json) | [`hacker_news_hiring_radar.py`](starters/python/hacker_news_hiring_radar.py) |
| **Bluesky Social Brand & Bio Email Monitor** | Bluesky Profiles, Author Feeds & Threads Scraper (`potent_armadillo_rf6/bluesky-social-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`06-bluesky-social-brand-monitor.json`](workflows/06-bluesky-social-brand-monitor.json) | [`bluesky_social_monitor.py`](starters/python/bluesky_social_monitor.py) |
| **Apple Podcasts Host Outreach Emails -> CRM & Slack** | Apple Podcasts Shows, Top Charts & RSS Episodes Scraper (`potent_armadillo_rf6/apple-podcasts-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`07-apple-podcasts-outreach-emails-crm.json`](workflows/07-apple-podcasts-outreach-emails-crm.json) | [`apple_podcasts_outreach.py`](starters/python/apple_podcasts_outreach.py) |
| **Steam Deals & Live Player Count Tracker** | Steam Games, Pricing, Deals & Live Player Counts Scraper (`potent_armadillo_rf6/steam-games-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`08-steam-deals-player-count-tracker.json`](workflows/08-steam-deals-player-count-tracker.json) | [`steam_deals_tracker.py`](starters/python/steam_deals_tracker.py) |
| **SEC Form D Funded Startups -> CRM / Webhook** | SEC Form D Startup Funding & Private Raises Intel (`potent_armadillo_rf6/sec-form-d-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`09-sec-form-d-funded-startups-crm-n8n.json`](workflows/09-sec-form-d-funded-startups-crm-n8n.json) | [`sec_form_d_funding_radar.py`](starters/python/sec_form_d_funding_radar.py) |
| **GitHub Rising Repos & Maintainer Leads** | GitHub Trending, Repos & Maintainer Leads Intel (`potent_armadillo_rf6/github-repo-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`10-github-rising-repos-maintainer-leads-n8n.json`](workflows/10-github-rising-repos-maintainer-leads-n8n.json) | [`github_rising_repos_leads.py`](starters/python/github_rising_repos_leads.py) |
| **Y Combinator Hiring Startups -> CRM & Sheets** | Y Combinator Startups & Hiring Directory Intel (`potent_armadillo_rf6/yc-companies-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`11-yc-startups-hiring-leads-crm.json`](workflows/11-yc-startups-hiring-leads-crm.json) | [`yc_startups_leads.py`](starters/python/yc_startups_leads.py) |
| **US Federal GovCon Awards Radar -> Slack & CRM** | US Federal Contracts & GovCon Awards Intel (`potent_armadillo_rf6/usaspending-contracts-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`12-usaspending-govcon-awards-radar.json`](workflows/12-usaspending-govcon-awards-radar.json) | [`usaspending_govcon_radar.py`](starters/python/usaspending_govcon_radar.py) |
| **npm & PyPI Package Adoption & Maintainer Leads** | npm & PyPI Package Adoption & Maintainer Intel (`potent_armadillo_rf6/package-registry-intel-actor`, *Pending Store Listing*; [Hub Samples](https://signal-feeds-hub.randy-232.workers.dev)) | [`13-npm-pypi-package-adoption-leads.json`](workflows/13-npm-pypi-package-adoption-leads.json) | [`package_adoption_leads.py`](starters/python/package_adoption_leads.py) |

## All 15 Apify Actors (5 Live on Store + 10 Pending Store Listing)

1. **Shopify Store Intel** *(Live on Apify Store)*: [`potent_armadillo_rf6/shopify-store-intel-actor`](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~shopify-store-intel-actor`)
2. **Greenhouse, Lever & Ashby ATS Jobs** *(Live on Apify Store)*: [`potent_armadillo_rf6/ats-jobs-intel-actor`](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~ats-jobs-intel-actor`)
3. **Workday & SmartRecruiters Enterprise ATS Jobs** *(Live on Apify Store)*: [`potent_armadillo_rf6/workday-smartrecruiters-ats-actor`](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) (`potent_armadillo_rf6~workday-smartrecruiters-ats-actor`)
4. **Apple App Store Apps, Reviews & Charts** *(Live on Apify Store)*: [`potent_armadillo_rf6/app-store-intel-actor`](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~app-store-intel-actor`)
5. **Google Play Store Apps, Search & Reviews** *(Live on Apify Store)*: [`potent_armadillo_rf6/google-play-intel-actor`](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~google-play-intel-actor`)
6. **WooCommerce & WordPress Store Leads & Tech Stack Intel** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/woocommerce-store-intel-actor` (`potent_armadillo_rf6~woocommerce-store-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))
7. **Bluesky Profiles, Author Feeds & Threads Scraper** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/bluesky-social-intel-actor` (`potent_armadillo_rf6~bluesky-social-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))
8. **Hacker News Intel** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/hacker-news-intel-actor` (`potent_armadillo_rf6~hacker-news-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))
9. **Apple Podcasts Shows, Top Charts & RSS Episodes Scraper** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/apple-podcasts-intel-actor` (`potent_armadillo_rf6~apple-podcasts-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))
10. **Steam Games, Pricing, Deals & Live Player Counts Scraper** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/steam-games-intel-actor` (`potent_armadillo_rf6~steam-games-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))
11. **SEC Form D Startup Funding & Private Raises Intel** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/sec-form-d-intel-actor` (`potent_armadillo_rf6~sec-form-d-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))
12. **GitHub Trending, Repos & Maintainer Leads Intel** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/github-repo-intel-actor` (`potent_armadillo_rf6~github-repo-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))
13. **Y Combinator Startups & Hiring Directory Intel** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/yc-companies-intel-actor` (`potent_armadillo_rf6~yc-companies-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))
14. **US Federal Contracts & GovCon Awards Intel** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/usaspending-contracts-intel-actor` (`potent_armadillo_rf6~usaspending-contracts-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))
15. **npm & PyPI Package Adoption & Maintainer Intel** *(Deployed & PPE-monetized; Pending Store Listing)*: `potent_armadillo_rf6/package-registry-intel-actor` (`potent_armadillo_rf6~package-registry-intel-actor`, [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))

---

## Option A: Import into n8n (Recommended)

1. Open your n8n workspace and select **Import from File** (or paste the JSON contents of any file in `workflows/`).
2. Create an **HTTP Header Auth** credential in n8n:
   - **Name:** `Authorization`
   - **Value:** `Bearer YOUR_APIFY_API_TOKEN`
   *(Alternatively, set `APIFY_TOKEN` in your n8n environment and use header `Authorization: =Bearer {{ $env.APIFY_TOKEN }}`.)*
3. Replace placeholder IDs inside the Sheets / Slack nodes (and set optional webhook env vars for Workflows 09–13):
   - `REPLACE_WITH_GOOGLE_SHEET_ID`
   - `REPLACE_WITH_SLACK_CHANNEL_ID`
   - `CRM_WEBHOOK_URL` / `CRM_WEBHOOK_SECRET` (Workflow 09), `DEVTOOLS_CRM_WEBHOOK_URL` / `DEVTOOLS_CRM_WEBHOOK_SECRET` (Workflow 10), `YC_CRM_WEBHOOK_URL` / `YC_CRM_WEBHOOK_SECRET` (Workflow 11), `GOVCON_CRM_WEBHOOK_URL` / `GOVCON_CRM_WEBHOOK_SECRET` (Workflow 12), and `PACKAGES_CRM_WEBHOOK_URL` / `PACKAGES_CRM_WEBHOOK_SECRET` (Workflow 13)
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
python3 starters/python/hacker_news_hiring_radar.py --dry-run
python3 starters/python/bluesky_social_monitor.py --dry-run
python3 starters/python/apple_podcasts_outreach.py --dry-run
python3 starters/python/steam_deals_tracker.py --dry-run
python3 starters/python/sec_form_d_funding_radar.py --dry-run
python3 starters/python/github_rising_repos_leads.py --dry-run
python3 starters/python/yc_startups_leads.py --dry-run
python3 starters/python/usaspending_govcon_radar.py --dry-run
python3 starters/python/package_adoption_leads.py --dry-run
```

### Run Live with `APIFY_TOKEN`

> **Environment Variable Reference:**
> - `APIFY_TOKEN`: Required by all 13 Python starters (`starters/python/*.py`) and optional n8n `={{ $env.APIFY_TOKEN }}` HTTP Header Auth expressions.
> - `APIFY_API_TOKEN`: Used by the companion [`signal-feeds-mcp`](https://github.com/randysalars/signal-feeds-mcp) server for live Apify Pay-Per-Event Actor runs (matching `docs/directory-submissions.md`).
> - `SIGNAL_FEEDS_API_KEY`: Used by `signal-feeds-mcp` and [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev) (`X-API-Key`) for full weekly suite dataset downloads and authenticated triggers (public catalog, `/drops`, `/samples/{suite}`, and Remote HTTP MCP discovery require no key).
> - `CRM_WEBHOOK_URL` / `CRM_WEBHOOK_SECRET` (Workflow 09), `DEVTOOLS_CRM_WEBHOOK_URL` / `DEVTOOLS_CRM_WEBHOOK_SECRET` (Workflow 10), `YC_CRM_WEBHOOK_URL` / `YC_CRM_WEBHOOK_SECRET` (Workflow 11), `GOVCON_CRM_WEBHOOK_URL` / `GOVCON_CRM_WEBHOOK_SECRET` (Workflow 12), and `PACKAGES_CRM_WEBHOOK_URL` / `PACKAGES_CRM_WEBHOOK_SECRET` (Workflow 13): Optional n8n environment variables for forwarding `crmPayload` objects to external webhooks.

```bash
export APIFY_TOKEN="your_apify_api_token"

# 1. Enrich Shopify domains and export qualified leads to CSV
python3 starters/python/enrich_shopify_leads.py \
  --stores allbirds.com gymshark.com ridge.com \
  --output shopify_leads.csv

# 2. Track competitor hiring & salary ranges across 5 ATS platforms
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

# 5. Fetch & filter Hacker News Who's Hiring remote tech leads
python3 starters/python/hacker_news_hiring_radar.py \
  --keywords Python TypeScript Rust AI \
  --output hn_whos_hiring_leads.csv

# 6. Monitor Bluesky handles for high-engagement posts and bio email leads
python3 starters/python/bluesky_social_monitor.py \
  --handles bsky.app safety.bsky.app \
  --min-likes 10 \
  --output bluesky_monitor_results.csv

# 7. Extract Apple Podcasts top chart shows with RSS ownerEmail for outreach
python3 starters/python/apple_podcasts_outreach.py \
  --country us --top-charts-limit 25 \
  --output apple_podcasts_outreach.csv

# 8. Track discounted Steam games (30%+ off) with 1,000+ live players
python3 starters/python/steam_deals_tracker.py \
  --featured-lists specials top_sellers \
  --min-discount 30 --min-players 1000 \
  --output steam_deals_tracked.csv

# 9. Track non-pooled SEC Form D Tech/Healthcare/SaaS raises ($250K+ sold)
python3 starters/python/sec_form_d_funding_radar.py \
  --lookback-days 7 --min-amount-sold 250000 \
  --output sec_form_d_funded_startups.csv

# 10. Discover rising GitHub repos ranked by starsPerDay with maintainer leads
python3 starters/python/github_rising_repos_leads.py \
  --queries "mcp server" "ai agent" devtools \
  --created-within-days 30 --min-stars 50 \
  --output github_rising_repos_leads.csv

# 11. Pull hiring Y Combinator B2B startups (5-250 team size) to CSV
python3 starters/python/yc_startups_leads.py \
  --industries B2B --statuses Active \
  --min-team-size 5 --max-team-size 250 \
  --output yc_startups_leads.csv

# 12. Track recent US Federal GovCon contract awards ($100K+ IT/Cyber NAICS)
python3 starters/python/usaspending_govcon_radar.py \
  --keywords cloud cybersecurity ai software \
  --naics-codes 541511 541512 541519 \
  --lookback-days 14 --min-award-amount 100000 \
  --output usaspending_govcon_awards.csv

# 13. Discover high-adoption npm & PyPI packages (10K+ weekly downloads) & maintainer leads
python3 starters/python/package_adoption_leads.py \
  --npm-queries mcp ai-agent llm-sdk \
  --pypi-packages mcp pydantic-ai fastmcp \
  --min-weekly-downloads 10000 \
  --output package_adoption_leads.csv
```

---

## Proof-First Developer Tutorials (`docs/tutorials/`)

Ready-to-publish tutorial drafts grounded in verified live run benchmarks:

1. [`docs/tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md`](docs/tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md): Enrich Shopify and WooCommerce store leads without headless browsers.
2. [`docs/tutorials/02-multi-ats-hiring-radar-greenhouse-workday-hn.md`](docs/tutorials/02-multi-ats-hiring-radar-greenhouse-workday-hn.md): Multi-ATS + Hacker News hiring radar across Greenhouse, Lever, Ashby, Workday, SmartRecruiters, and HN Who's Hiring.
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

- **n8n Templates & Launch Drafts:** Ready-to-paste titles, SEO descriptions, setup checklists, and Dev.to / Reddit posts for submitting all 13 workflows (covering all 15 Apify Actors) to `n8n.io/workflows` live in [`docs/n8n-community-listings.md`](docs/n8n-community-listings.md).
- **MCP Directories, RapidAPI Hub & Developer Channels:** Ready-to-submit packets for `smithery.ai`, `mcp.so`, `glama.ai`, `awesome-mcp-servers`, RapidAPI Hub, Show HN, `r/n8n`, and `r/webscraping` live in [`docs/directory-submissions.md`](docs/directory-submissions.md).
- **Reliability Audit & Monetization Guide:** Deterministic triggers, retry/idempotency, PPE cost caps, hosted Signal Feeds conversion, and `scripts/audit_workflow_reliability.py` usage live in [`docs/reliability-and-monetization-guide.md`](docs/reliability-and-monetization-guide.md).

---

## Local Verification & Tests

```bash
python3 -m py_compile starters/python/*.py scripts/*.py tests/*.py
python3 scripts/apply_affiliate.py --code wn3iw2 --check
python3 -m unittest discover -s tests -v
```
