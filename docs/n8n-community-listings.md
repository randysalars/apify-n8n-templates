# n8n Community Templates & Launch Publishing Kit

Ready-to-paste copy for submitting all three workflows to the [official n8n Templates library](https://n8n.io/workflows) plus Dev.to and Reddit launch posts.

> Tip: Before publishing links publicly, run `python3 scripts/apply_affiliate.py --code YOUR_FPR_CODE` to inject `?fpr=YOUR_FPR_CODE` across `README.md`, `workflows/*.json`, and `docs/*.md`.

---

## Template 1: Shopify + Klaviyo B2B Lead Enrichment to Google Sheets

**File:** `workflows/01-shopify-klaviyo-lead-enrichment-sheets.json`  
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

## Community Launch Posts (Dev.to & Reddit)

### Dev.to Article Draft

**Title:** 3 Zero-Browser n8n Workflows for B2B Lead Enrichment, ATS Hiring Radars, and App Store Pain-Point Mining

**Body Outline:**
- **The Problem:** Most scraping workflows in n8n rely on brittle headless browsers that hit 403s, burn proxies, and break on DOM changes.
- **The Solution:** Pair n8n with zero-browser, Pay-Per-Event JSON APIs on Apify Store:
  1. **Shopify + Klaviyo Lead Enrichment:** [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) detects 24 e-commerce apps, contact emails, and sitemap catalog counts even when `/products.json` is blocked.
  2. **5-Platform ATS Hiring & Salary Radar:** Combine [Greenhouse/Lever/Ashby](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) and [Workday/SmartRecruiters](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) into one normalized Slack digest.
  3. **Cross-Store 1-2 Star App Review Miner:** Combine [Apple App Store Intel](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) and [Google Play Intel](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) with `reviewsOnly: true` and `maxRating: 2`.
- **Try Without Spending Credits:** Clone the starter repo and run any Python script with `--dry-run` to inspect exact REST payloads before running live.

### Reddit Post (`r/n8n` / `r/SaaS`)

**Title:** I built 3 import-ready n8n templates for Shopify tech-stack enrichment, 5-ATS competitor hiring radars, and iOS/Android 1-star review mining

**Body:**
Sharing 3 production n8n workflow JSONs (plus zero-dependency Python CLI starters) I put together for B2B growth and product teams:

1. **Shopify + Klaviyo/Gorgias Lead Enrichment -> Google Sheets:** Reads domains from Sheets, checks Shopify markers, contact pages, 24 installed apps, and sitemap catalog size via [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2), and writes qualified leads back.
2. **Daily Competitor Hiring & Salary Radar -> Slack + Sheets:** Runs [Greenhouse/Lever/Ashby](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) and [Workday/SmartRecruiters](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) in parallel, merges & deduplicates roles, and highlights extracted salary ranges in Slack Block Kit.
3. **Weekly 1-2 Star App Review Pain-Point Miner -> Slack:** Pulls 1-2 star reviews from [Apple App Store](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) and [Google Play](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`reviewsOnly: true`, `maxRating: 2`), tags common complaint themes, and includes a drop-in LLM summarization prompt.

All workflows use standard n8n credential placeholders (no hardcoded tokens) and ship with `--dry-run` Python starters if you prefer running them from cron/CI. Happy to answer questions on the n8n Code nodes or Apify sync payloads!
