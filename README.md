# Apify n8n Workflow Templates & Python Starter Kits

Production-ready, import-ready **n8n workflow templates**, **zero-dependency Python starters**, and **proof-first developer tutorials** powered by 7 fast, browserless, Pay-Per-Event Apify Actors (5 live on Apify Store + 2 deployed & pending Store publication).

No fragile selectors, no proxy headaches, and server-side filtering before billing.

## Quickstart Matrix

| Use Case | Apify Store Actor(s) | n8n Workflow JSON | Python Starter (Zero Deps) |
| --- | --- | --- | --- |
| **Shopify + Klaviyo Lead Enrichment** | [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) | [`01-shopify-klaviyo-lead-enrichment-sheets.json`](workflows/01-shopify-klaviyo-lead-enrichment-sheets.json) | [`enrich_shopify_leads.py`](starters/python/enrich_shopify_leads.py) |
| **5-Platform Competitor Hiring & Salary Radar** | [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) + [Workday & SmartRecruiters Enterprise ATS Jobs](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) | [`02-daily-competitor-ats-hiring-salary-radar-slack.json`](workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json) | [`track_competitor_hiring.py`](starters/python/track_competitor_hiring.py) |
| **iOS & Android 1-2 Star Review Pain-Point Miner** | [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) + [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) | [`03-ios-android-competitor-1star-review-painpoint-miner.json`](workflows/03-ios-android-competitor-1star-review-painpoint-miner.json) | [`mine_app_review_painpoints.py`](starters/python/mine_app_review_painpoints.py) |
| **WooCommerce & WordPress Store Leads -> Slack / CRM** | [WooCommerce & WordPress Store Leads & Tech Stack Intel](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) *(Upcoming / Pending Apify Store Publication)* | [`04-woocommerce-wordpress-store-leads-crm.json`](workflows/04-woocommerce-wordpress-store-leads-crm.json) | [`woocommerce_store_leads.py`](starters/python/woocommerce_store_leads.py) |
| **Hacker News Who's Hiring Remote Tech Radar** | [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) *(Upcoming / Pending Apify Store Publication)* | [`05-hacker-news-whos-hiring-radar.json`](workflows/05-hacker-news-whos-hiring-radar.json) | [`hacker_news_hiring_radar.py`](starters/python/hacker_news_hiring_radar.py) |

## All 7 Apify Actors (5 Live on Store + 2 Upcoming)

1. **Shopify Store Intel:** [`potent_armadillo_rf6/shopify-store-intel-actor`](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~shopify-store-intel-actor`)
2. **Greenhouse, Lever & Ashby ATS Jobs:** [`potent_armadillo_rf6/ats-jobs-intel-actor`](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~ats-jobs-intel-actor`)
3. **Workday & SmartRecruiters Enterprise ATS Jobs:** [`potent_armadillo_rf6/workday-smartrecruiters-ats-actor`](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) (`potent_armadillo_rf6~workday-smartrecruiters-ats-actor`)
4. **Apple App Store Apps, Reviews & Charts:** [`potent_armadillo_rf6/app-store-intel-actor`](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~app-store-intel-actor`)
5. **Google Play Store Apps, Search & Reviews:** [`potent_armadillo_rf6/google-play-intel-actor`](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~google-play-intel-actor`)
6. **WooCommerce & WordPress Store Leads & Tech Stack Intel** *(Upcoming / Pending Apify Store Publication — deployed & monetized; queued for the next 24h Store publication window due to Apify's 5-Actor/24h cap)*: [`potent_armadillo_rf6/woocommerce-store-intel-actor`](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~woocommerce-store-intel-actor`)
7. **Hacker News Intel** *(Upcoming / Pending Apify Store Publication — deployed & monetized; queued for the next 24h Store publication window due to Apify's 5-Actor/24h cap)*: [`potent_armadillo_rf6/hacker-news-intel-actor`](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~hacker-news-intel-actor`)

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
4. Read the Sticky Notes inside each workflow canvas for tab names, filtering rules, CRM webhook mapping, and optional LLM prompt wiring.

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

Ready-to-paste titles, SEO descriptions, setup checklists, and Dev.to / Reddit posts for submitting all 5 workflows to `n8n.io/workflows` live in [`docs/n8n-community-listings.md`](docs/n8n-community-listings.md).

---

## Local Verification & Tests

```bash
python3 -m py_compile starters/python/*.py scripts/*.py tests/*.py
python3 -m unittest discover -s tests -v
```
