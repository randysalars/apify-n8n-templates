# n8n Community Templates & Launch Publishing Kit

Ready-to-paste copy for submitting all five workflows to the [official n8n Templates library](https://n8n.io/workflows) plus Dev.to, Hashnode, and Reddit launch posts.

> Tip: Before publishing links publicly, run `python3 scripts/apply_affiliate.py --code YOUR_FPR_CODE` to inject `?fpr=YOUR_FPR_CODE` across `README.md`, `workflows/*.json`, `starters/python/*.py`, and `docs/**/*.md`.

---

## Template 1: Shopify + Klaviyo B2B Lead Enrichment to Google Sheets

**File:** `workflows/01-shopify-klaviyo-lead-enrichment-sheets.json`  
**Python Starter:** `starters/python/enrich_shopify_leads.py`  
**Featured Actor:** [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2)

### n8n Listing Metadata
- **Title:** Enrich Shopify Store Leads with Emails, Klaviyo/Gorgias Tech Stack & Catalog Size to Google Sheets
- **Category Tags:** `Sales`, `Lead Generation`, `E-commerce`, `Google Sheets`, `Apify`
- **SEO Summary (155 chars):** Automatically enrich store domains with verified Shopify status, public emails, Klaviyo/Gorgias/Recharge stack, and sitemap catalog size in Google Sheets.

### Description (Paste into n8n Template Body)
This workflow reads store domains from Google Sheets, enriches them in batches of 50 using the **Shopify Store Intel** Apify Actor (`potent_armadillo_rf6/shopify-store-intel-actor`), and writes qualified B2B leads back to your spreadsheet.

Unlike fragile scrapers that break when `/products.json` returns HTTP 403 or 429, this Actor parses homepage HTML, JSON-LD Organization schemas, 1-hop `/pages/contact` links, and `/sitemap.xml` child product/collection sitemaps. Non-Shopify sites are filtered server-side (`onlyShopify: true`) before billing.

### Setup Steps
1. Create an Apify account and grab your API token, then open the [Shopify Store Intel Actor](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2).
2. In n8n, create an **HTTP Header Auth** credential with Name `Authorization` and Value `Bearer YOUR_APIFY_TOKEN` (or use `={{ $env.APIFY_TOKEN }}`).
3. Connect your **Google Sheets OAuth2** credential and replace `REPLACE_WITH_GOOGLE_SHEET_ID` in both Sheets nodes.
4. Create an `InputDomains` tab with a `domain` column and an `EnrichedLeads` tab, then click **Execute workflow**.

---

## Template 2: Daily Competitor ATS Hiring & Salary Radar to Slack

**File:** `workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json`  
**Python Starter:** `starters/python/track_competitor_hiring.py`  
**Featured Actors:**
- [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2)
- [Workday & SmartRecruiters Enterprise ATS Jobs](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2)

### n8n Listing Metadata
- **Title:** Daily Competitor Hiring & Salary Radar Across 5 ATS Platforms (Greenhouse, Lever, Ashby, Workday, SmartRecruiters) to Slack
- **Category Tags:** `Competitive Intelligence`, `HR & Recruiting`, `Sales Intelligence`, `Slack`, `Google Sheets`
- **SEO Summary (155 chars):** Monitor competitor job postings, extracted salary ranges, and remote flags across 5 major ATS platforms every morning in Slack and Google Sheets.

### Description (Paste into n8n Template Body)
Track what your competitors are building before they announce it. Every morning at 08:00, this workflow queries two fast, browserless Apify Actors in parallel:
1. [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) for high-growth startups and AI labs.
2. [Workday & SmartRecruiters Enterprise ATS Jobs](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) for Fortune 500 and enterprise competitors.

It merges both feeds, deduplicates roles, prioritizes postings with extracted salary bands, sends a formatted Block Kit digest to Slack, and archives every role to Google Sheets.

### Setup Steps
1. Create an **HTTP Header Auth** credential in n8n (`Authorization: Bearer YOUR_APIFY_TOKEN`).
2. Edit the **Set Target Companies & Keywords** node with your competitor slugs, Workday career URLs, SmartRecruiters slugs, and target role keywords.
3. Connect your **Slack OAuth** credential (`REPLACE_WITH_SLACK_CHANNEL_ID`) and **Google Sheets OAuth2** credential (`REPLACE_WITH_GOOGLE_SHEET_ID`, tab `HiringArchive`).

---

## Template 3: iOS & Android Competitor 1-2 Star Review Pain-Point Miner

**File:** `workflows/03-ios-android-competitor-1star-review-painpoint-miner.json`  
**Python Starter:** `starters/python/mine_app_review_painpoints.py`  
**Featured Actors:**
- [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2)
- [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2)

### n8n Listing Metadata
- **Title:** Weekly iOS & Android Competitor 1-2 Star App Review Pain-Point Miner to Slack
- **Category Tags:** `Product Management`, `Market Research`, `App Store`, `Google Play`, `Slack`
- **SEO Summary (155 chars):** Pull recent 1-star and 2-star reviews from Apple App Store and Google Play competitors, cluster churn themes, and deliver a weekly Slack digest.

### Description (Paste into n8n Template Body)
Turn competitor customer complaints into product roadmap wins and outbound battlecards. Every Monday at 09:00, this workflow fetches recent 1-star and 2-star reviews in parallel from both mobile app stores:
- [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) (`reviewsOnly: true`, `maxRating: 2`)
- [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`reviewsOnly: true`, `maxRating: 2`)

Because both Actors filter ratings server-side before billing, you never pay for 3-to-5 star noise. An included Code node tags recurring themes (Crashes, Login Friction, Pricing, Performance, Support) and formats a Slack digest, while a sticky note provides a drop-in LLM summarization prompt.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to both HTTP Request nodes.
2. Edit **Set Competitor App IDs** with target iOS Track IDs and Android package IDs.
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`), and optionally insert an OpenAI/Anthropic/Gemini node using the prompt documented inside the canvas sticky note.

---

## Template 4: WooCommerce & WordPress Store Leads to Slack & CRM

**File:** `workflows/04-woocommerce-wordpress-store-leads-crm.json`  
**Python Starter:** `starters/python/woocommerce_store_leads.py`  
**Featured Actor:** [WooCommerce & WordPress Store Leads & Tech Stack Intel](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) *(Upcoming / Pending Apify Store Publication — built, verified, deployed, and monetized; public Store listing queued for the next 24h window)*

### n8n Listing Metadata
- **Title:** Enrich WooCommerce & WordPress Store Leads with Plugins, Theme, Contacts & Catalog Size to Slack/CRM
- **Category Tags:** `Sales`, `Lead Generation`, `E-commerce`, `WordPress`, `Slack`
- **SEO Summary (155 chars):** Enrich WooCommerce domains with active theme, installed plugins, emails, social handles, and sitemap catalog size, then alert Slack or push to CRM.

### Description (Paste into n8n Template Body)
Enrich WordPress and WooCommerce prospect lists without headless browsers or fragile `/wp-json/wc/store/v1/products` assumptions. This workflow submits store domains to the **WooCommerce Store Intel** Actor (`onlyWooCommerce: true`), gates on confirmed WooCommerce storefronts that expose at least one email or social link, and formats both a Slack Block Kit lead card and a flat `crmPayload` JSON object ready for any CRM webhook.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Run WooCommerce Store Intel Actor**.
2. Edit **Set Target Store Domains** with up to 500 domains per batch.
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`) or forward `$json.crmPayload` to your HubSpot/Pipedrive/Clay webhook.

---

## Template 5: Hacker News Who's Hiring Remote Tech Radar

**File:** `workflows/05-hacker-news-whos-hiring-radar.json`  
**Python Starter:** `starters/python/hacker_news_hiring_radar.py`  
**Featured Actor:** [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) *(Upcoming / Pending Apify Store Publication — built, verified, deployed, and monetized; public Store listing queued for the next 24h window)*

### n8n Listing Metadata
- **Title:** Hacker News Who's Hiring Remote Tech Radar (Keyword & Salary Filter) to Slack & Google Sheets
- **Category Tags:** `HR & Recruiting`, `Sales Intelligence`, `Developer Tools`, `Slack`, `Google Sheets`
- **SEO Summary (155 chars):** Pull remote Hacker News Who's Hiring posts, filter by tech stack keywords and disclosed salary ranges, and deliver matches to Slack and Google Sheets.

### Description (Paste into n8n Template Body)
Turn monthly Hacker News Who's Hiring threads into a structured recruiting and agency lead feed. This workflow runs the **Hacker News Intel** Actor with `{"mode":"whoIsHiring","remoteOnly":true,"maxItems":50}`, filters posts against your target tech stack keywords (`Python`, `TypeScript`, `React`, `Go`, `Rust`, `AI`, `LLM`, `Postgres`) and compensation mentions, ranks salary-disclosed leads first, posts a Slack Block Kit digest, and archives every match to Google Sheets (`HNHiringLeads`).

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch HN Who's Hiring Posts**.
2. Customize `techKeywords` and `requireSalary` inside **Set HN Radar Filters**.
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`) and Google Sheets (`REPLACE_WITH_GOOGLE_SHEET_ID`, tab `HNHiringLeads`).

---

## Proof-First Developer Tutorial Drafts

1. [`docs/tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md`](tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md)
2. [`docs/tutorials/02-multi-ats-hiring-radar-greenhouse-workday-hn.md`](tutorials/02-multi-ats-hiring-radar-greenhouse-workday-hn.md)
3. [`docs/tutorials/03-ios-android-low-rating-review-mining.md`](tutorials/03-ios-android-low-rating-review-mining.md)

---

## Community Launch Posts (Dev.to & Reddit)

### Dev.to Article Draft

**Title:** 5 Zero-Browser n8n Workflows for E-Commerce Lead Enrichment, Multi-ATS + HN Hiring Radars, and App Store Pain-Point Mining

**Body Outline:**
- **The Problem:** Most scraping workflows in n8n rely on brittle headless browsers that hit 403s, burn proxies, and break on DOM changes.
- **The Solution:** Pair n8n with zero-browser, Pay-Per-Event JSON APIs on Apify Store:
  1. **Shopify + Klaviyo Lead Enrichment:** [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) detects 24 e-commerce apps, contact emails, and sitemap catalog counts even when `/products.json` is blocked.
  2. **5-Platform ATS Hiring & Salary Radar:** Combine [Greenhouse/Lever/Ashby](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) and [Workday/SmartRecruiters](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) into one normalized Slack digest.
  3. **Cross-Store 1-2 Star App Review Miner:** Combine [Apple App Store Intel](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) and [Google Play Intel](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) with `reviewsOnly: true` and `maxRating: 2`.
  4. **WooCommerce & WordPress Store Leads:** [WooCommerce Store Intel](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) *(Upcoming / Pending Apify Store Publication)* extracts themes, plugins, contact emails, social links, and sitemap product counts (`3/3` live stores in `6.6s`).
  5. **Hacker News Who's Hiring Remote Radar:** [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) *(Upcoming / Pending Apify Store Publication)* filters remote hiring posts by tech keywords and disclosed compensation.
- **Try Without Spending Credits:** Clone the starter repo and run any Python script with `--dry-run` to inspect exact REST payloads before running live.

### Reddit Post (`r/n8n` / `r/SaaS`)

**Title:** I built 5 import-ready n8n templates for Shopify/WooCommerce tech-stack enrichment, 5-ATS + HN hiring radars, and iOS/Android 1-star review mining

**Body:**
Sharing 5 production n8n workflow JSONs (plus zero-dependency Python CLI starters) I put together for B2B growth and product teams:

1. **Shopify + Klaviyo/Gorgias Lead Enrichment -> Google Sheets:** Reads domains from Sheets, checks Shopify markers, contact pages, 24 installed apps, and sitemap catalog size via [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2), and writes qualified leads back.
2. **Daily Competitor Hiring & Salary Radar -> Slack + Sheets:** Runs [Greenhouse/Lever/Ashby](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) and [Workday/SmartRecruiters](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) in parallel, merges & deduplicates roles, and highlights extracted salary ranges in Slack Block Kit.
3. **Weekly 1-2 Star App Review Pain-Point Miner -> Slack:** Pulls 1-2 star reviews from [Apple App Store](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) and [Google Play](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`reviewsOnly: true`, `maxRating: 2`), tags common complaint themes, and includes a drop-in LLM summarization prompt.
4. **WooCommerce & WordPress Store Leads -> Slack / CRM:** Enriches WordPress/WooCommerce domains via [WooCommerce Store Intel](https://apify.com/potent_armadillo_rf6/woocommerce-store-intel-actor?fpr=wn3iw2) *(Upcoming / Pending Apify Store Publication)*, filters for confirmed WooCommerce stores with emails or social links, and outputs both Slack blocks and a flat `crmPayload`.
5. **Hacker News Who's Hiring Remote Radar -> Slack + Sheets:** Calls [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) *(Upcoming / Pending Apify Store Publication)* (`mode: whoIsHiring`, `remoteOnly: true`, `maxItems: 50`), filters by tech keywords and salary mentions, and sends matches to Slack and Google Sheets.

All workflows use standard n8n credential placeholders (no hardcoded tokens) and ship with `--dry-run` Python starters if you prefer running them from cron/CI. Happy to answer questions on the n8n Code nodes or Apify sync payloads!
