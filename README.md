# Apify n8n Workflow Templates & Python Starter Kits

Production-ready, import-ready **8 n8n workflow templates**, **8 zero-dependency Python starters**, and **proof-first developer tutorials** powered by **10 fast, browserless, Pay-Per-Event Apify Actors** (5 live on Apify Store + 5 deployed & PPE-monetized, pending Apify Store publication).

No fragile selectors, no proxy headaches, and server-side filtering before billing.

> **Live Sample Explorer, OpenAPI 3.1 Gateway, `/llms.txt` & MCP Server**
> Want to preview real JSON/CSV outputs, connect an AI agent, wire a REST client, or skip running scrapers altogether?
> - **Live Portal & Sample Explorer:** [https://signal-feeds-hub.randy-232.workers.dev](https://signal-feeds-hub.randy-232.workers.dev) (explore live JSON/CSV samples & subscribe to weekly B2B data feeds)
> - **Zero-Dependency MCP Server:** [https://github.com/randysalars/signal-feeds-mcp](https://github.com/randysalars/signal-feeds-mcp) (for Claude Desktop, Cursor, Windsurf, and Gemini CLI)
> - **OpenAPI 3.1 Spec & `/llms.txt`:** [https://signal-feeds-hub.randy-232.workers.dev/openapi.json](https://signal-feeds-hub.randy-232.workers.dev/openapi.json) · [https://signal-feeds-hub.randy-232.workers.dev/llms.txt](https://signal-feeds-hub.randy-232.workers.dev/llms.txt)

## Quickstart Matrix (8 Workflows & 8 Python Starters)

| Use Case | Apify Actor(s) | n8n Workflow JSON | Python Starter (Zero Deps) |
| --- | --- | --- | --- |
| **Shopify + Klaviyo Lead Enrichment** | [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) | [`01-shopify-klaviyo-lead-enrichment-sheets.json`](workflows/01-shopify-klaviyo-lead-enrichment-sheets.json) | [`enrich_shopify_leads.py`](starters/python/enrich_shopify_leads.py) |
| **5-Platform Competitor Hiring & Salary Radar** | [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) + [Workday & SmartRecruiters Enterprise ATS Jobs](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) | [`02-daily-competitor-ats-hiring-salary-radar-slack.json`](workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json) | [`track_competitor_hiring.py`](starters/python/track_competitor_hiring.py) |
| **iOS & Android 1-2 Star Review Pain-Point Miner** | [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) + [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) | [`03-ios-android-competitor-1star-review-painpoint-miner.json`](workflows/03-ios-android-competitor-1star-review-painpoint-miner.json) | [`mine_app_review_painpoints.py`](starters/python/mine_app_review_painpoints.py) |
| **WooCommerce & WordPress Store Leads -> Slack / CRM** | [WooCommerce & WordPress Store Leads & Tech Stack Intel](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) *(Deployed & PPE-monetized; Pending Apify Store Publication)* | [`04-woocommerce-wordpress-store-leads-crm.json`](workflows/04-woocommerce-wordpress-store-leads-crm.json) | [`woocommerce_store_leads.py`](starters/python/woocommerce_store_leads.py) |
| **Hacker News Who's Hiring Remote Tech Radar** | [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) *(Deployed & PPE-monetized; Pending Apify Store Publication)* | [`05-hacker-news-whos-hiring-radar.json`](workflows/05-hacker-news-whos-hiring-radar.json) | [`hacker_news_hiring_radar.py`](starters/python/hacker_news_hiring_radar.py) |
| **Bluesky Social Brand & Bio Email Monitor** | [Bluesky Profiles, Author Feeds & Threads Scraper](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2) *(Deployed & PPE-monetized; Pending Apify Store Publication)* | [`06-bluesky-social-brand-monitor.json`](workflows/06-bluesky-social-brand-monitor.json) | [`bluesky_social_monitor.py`](starters/python/bluesky_social_monitor.py) |
| **Apple Podcasts Host Outreach Emails -> CRM & Slack** | [Apple Podcasts Shows, Top Charts & RSS Episodes Scraper](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2) *(Deployed & PPE-monetized; Pending Apify Store Publication)* | [`07-apple-podcasts-outreach-emails-crm.json`](workflows/07-apple-podcasts-outreach-emails-crm.json) | [`apple_podcasts_outreach.py`](starters/python/apple_podcasts_outreach.py) |
| **Steam Deals & Live Player Count Tracker** | [Steam Games, Pricing, Deals & Live Player Counts Scraper](https://apify.com/potent_armadillo_rf6/steam-games-intel-actor?fpr=wn3iw2) *(Deployed & PPE-monetized; Pending Apify Store Publication)* | [`08-steam-deals-player-count-tracker.json`](workflows/08-steam-deals-player-count-tracker.json) | [`steam_deals_tracker.py`](starters/python/steam_deals_tracker.py) |

## All 10 Apify Actors (5 Live on Store + 5 Pending Store Publication)

1. **Shopify Store Intel** *(Live on Apify Store)*: [`potent_armadillo_rf6/shopify-store-intel-actor`](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~shopify-store-intel-actor`)
2. **Greenhouse, Lever & Ashby ATS Jobs** *(Live on Apify Store)*: [`potent_armadillo_rf6/ats-jobs-intel-actor`](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~ats-jobs-intel-actor`)
3. **Workday & SmartRecruiters Enterprise ATS Jobs** *(Live on Apify Store)*: [`potent_armadillo_rf6/workday-smartrecruiters-ats-actor`](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) (`potent_armadillo_rf6~workday-smartrecruiters-ats-actor`)
4. **Apple App Store Apps, Reviews & Charts** *(Live on Apify Store)*: [`potent_armadillo_rf6/app-store-intel-actor`](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~app-store-intel-actor`)
5. **Google Play Store Apps, Search & Reviews** *(Live on Apify Store)*: [`potent_armadillo_rf6/google-play-intel-actor`](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~google-play-intel-actor`)
6. **WooCommerce & WordPress Store Leads & Tech Stack Intel** *(Deployed & PPE-monetized; Pending Apify Store Publication)*: [`potent_armadillo_rf6/woocommerce-store-intel-actor`](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~woocommerce-store-intel-actor`)
7. **Bluesky Profiles, Author Feeds & Threads Scraper** *(Deployed & PPE-monetized; Pending Apify Store Publication)*: [`potent_armadillo_rf6/bluesky-social-intel-actor`](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~bluesky-social-intel-actor`)
8. **Hacker News Intel** *(Deployed & PPE-monetized; Pending Apify Store Publication)*: [`potent_armadillo_rf6/hacker-news-intel-actor`](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~hacker-news-intel-actor`)
9. **Apple Podcasts Shows, Top Charts & RSS Episodes Scraper** *(Deployed & PPE-monetized; Pending Apify Store Publication)*: [`potent_armadillo_rf6/apple-podcasts-intel-actor`](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~apple-podcasts-intel-actor`)
10. **Steam Games, Pricing, Deals & Live Player Counts Scraper** *(Deployed & PPE-monetized; Pending Apify Store Publication)*: [`potent_armadillo_rf6/steam-games-intel-actor`](https://apify.com/potent_armadillo_rf6/steam-games-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~steam-games-intel-actor`)

---

## Option A: Import into n8n (Recommended)

1. Open your n8n workspace and select **Import from File** (or paste the JSON contents of any file in `workflows/`).
2. Create an **HTTP Header Auth** credential in n8n:
   - **Name:** `Authorization`
   - **Value:** `Bearer YOUR_APIFY_API_TOKEN`
   *(Alternatively, set `APIFY_TOKEN` in your n8n environment and use header `Authorization: =Bearer {{ $env.APIFY_TOKEN }}`.)*
3. Replace placeholder IDs inside the Sheets / Slack nodes:
   - `REPLACE_WITH_GOOGLE_SHEET_ID`
   - `REPLACE_WITH_SLACK_CHANNEL_ID`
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
```

### Run Live with `APIFY_TOKEN`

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

- **n8n Templates & Launch Drafts:** Ready-to-paste titles, SEO descriptions, setup checklists, and Dev.to / Reddit posts for submitting all 8 workflows to `n8n.io/workflows` live in [`docs/n8n-community-listings.md`](docs/n8n-community-listings.md).
- **MCP Directories, RapidAPI Hub & Developer Channels:** Ready-to-submit packets for `smithery.ai`, `mcp.so`, `glama.ai`, `awesome-mcp-servers`, RapidAPI Hub, Show HN, `r/n8n`, and `r/webscraping` live in [`docs/directory-submissions.md`](docs/directory-submissions.md).

---

## Local Verification & Tests

```bash
python3 -m py_compile starters/python/*.py scripts/*.py tests/*.py
python3 scripts/apply_affiliate.py --code wn3iw2 --check
python3 -m unittest discover -s tests -v
```
