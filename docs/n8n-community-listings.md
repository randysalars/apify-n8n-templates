# n8n Community Templates & Launch Publishing Kit

Ready-to-paste copy for submitting the 8 workflows in `workflows/` to the [official n8n Templates library](https://n8n.io/workflows) plus Dev.to, Hashnode, and Reddit launch posts covering the 8 Apify Actors they use.

> **Changed on December 26, 2026.** Four Actors were renamed and two were merged into them. Ten other Actors are being unpublished, and the five workflows that used them (05, 08, 09, 10 and 13) moved to [`retired/`](../retired/README.md). Do not submit the retired workflows. The template numbers below still match the workflow file numbers, so some numbers are skipped.

> Apify Store status: the **8 Apify Actors** used by these 8 workflows are live on Apify Store: `ecommerce-store-checker`, `career-site-jobs-scraper`, `app-store-intel-actor`, `google-play-intel-actor`, `bluesky-social-intel-actor`, `apple-podcasts-intel-actor`, `yc-companies-scraper` and `federal-contracts-expiring-awards`.

> Tip: Before publishing links publicly, run `python3 scripts/apply_affiliate.py --code YOUR_FPR_CODE` to inject `?fpr=YOUR_FPR_CODE` across `README.md`, `workflows/*.json`, `starters/python/*.py`, and `docs/**/*.md`.

---

## Template 1: Shopify + Klaviyo B2B Lead Enrichment to Google Sheets

**File:** `workflows/01-shopify-klaviyo-lead-enrichment-sheets.json`  
**Python Starter:** `starters/python/enrich_shopify_leads.py`  
**Featured Actor:** [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Enrich Shopify Store Leads with Emails, Klaviyo/Gorgias Tech Stack & Catalog Size to Google Sheets
- **Category Tags:** `Sales`, `Lead Generation`, `E-commerce`, `Google Sheets`, `Apify`
- **SEO Summary (155 chars):** Automatically enrich store domains with verified Shopify status, public emails, Klaviyo/Gorgias/Recharge stack, and sitemap catalog size in Google Sheets.

### Description (Paste into n8n Template Body)
This workflow reads store domains from Google Sheets, checks them in batches of 50 using the **Shopify & WooCommerce Store Checker** Apify Actor (`potent_armadillo_rf6/ecommerce-store-checker`), and writes qualified B2B leads back to your spreadsheet.

The Actor does not use a browser and does not depend on `/products.json`, which stores often block. It reads the store's home page, its contact or about page when the home page shows no email or phone, and its public sitemap for catalog size. With `onlyPlatform: "Shopify"`, stores on other platforms are left out and not charged. The price is $0.002 per store checked plus $0.00005 per run start.

### Setup Steps
1. Create an Apify account and grab your API token, then open the [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) Actor.
2. In n8n, create an **HTTP Header Auth** credential with Name `Authorization` and Value `Bearer YOUR_APIFY_TOKEN` (or use `={{ $env.APIFY_TOKEN }}`).
3. Connect your **Google Sheets OAuth2** credential and replace `REPLACE_WITH_GOOGLE_SHEET_ID` in both Sheets nodes.
4. Create an `InputDomains` tab with a `domain` column and an `EnrichedLeads` tab, then click **Execute workflow**.

---

## Template 2: Daily Competitor ATS Hiring & Salary Radar to Slack

**File:** `workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json`  
**Python Starter:** `starters/python/track_competitor_hiring.py`  
**Featured Actor:** [Career Site Jobs Scraper](https://apify.com/potent_armadillo_rf6/career-site-jobs-scraper?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Daily Competitor Hiring & Salary Radar Across 5 ATS Platforms (Greenhouse, Lever, Ashby, Workday, SmartRecruiters) to Slack
- **Category Tags:** `Competitive Intelligence`, `HR & Recruiting`, `Sales Intelligence`, `Slack`, `Google Sheets`
- **SEO Summary (155 chars):** Monitor competitor job postings, extracted salary ranges, and remote flags across 5 major ATS platforms every morning in Slack and Google Sheets.

### Description (Paste into n8n Template Body)
Track what your competitors are building before they announce it. Every morning at 08:00, this workflow calls one fast, browserless Apify Actor, [Career Site Jobs Scraper](https://apify.com/potent_armadillo_rf6/career-site-jobs-scraper?fpr=wn3iw2), which reads company job boards on Greenhouse, Lever, Ashby, Workday and SmartRecruiters in a single run.

It deduplicates roles, puts postings with a stated pay range first, sends a formatted Block Kit digest to Slack, and archives every role to Google Sheets. The price is $0.002 per job delivered plus $0.00005 per run start. `maxItems` caps what a run can cost.

### Setup Steps
1. Create an **HTTP Header Auth** credential in n8n (`Authorization: Bearer YOUR_APIFY_TOKEN`) and attach it to **Fetch Career Site Jobs**.
2. Edit the **Set Target Companies & Keywords** node. `companies` takes company names as they appear in the job board address (`stripe`), Greenhouse, Lever or Ashby board URLs, Workday career site URLs, and `smartrecruiters:CompanyName`.
3. Connect your **Slack OAuth** credential (`REPLACE_WITH_SLACK_CHANNEL_ID`) and **Google Sheets OAuth2** credential (`REPLACE_WITH_GOOGLE_SHEET_ID`, tab `HiringArchive`).

---

## Template 3: iOS & Android Competitor 1-2 Star Review Pain-Point Miner

**File:** `workflows/03-ios-android-competitor-1star-review-painpoint-miner.json`  
**Python Starter:** `starters/python/mine_app_review_painpoints.py`  
**Featured Actors:**
- [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*
- [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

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
**Featured Actor:** [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Enrich WooCommerce & WordPress Store Leads with Plugins, Theme, Contacts & Catalog Size to Slack/CRM
- **Category Tags:** `Sales`, `Lead Generation`, `E-commerce`, `WordPress`, `Slack`
- **SEO Summary (155 chars):** Enrich WooCommerce domains with active theme, installed plugins, emails, social handles, and sitemap catalog size, then alert Slack or push to CRM.

### Description (Paste into n8n Template Body)
Enrich WordPress and WooCommerce prospect lists without headless browsers. This workflow sends store domains to the **Shopify & WooCommerce Store Checker** Actor with `onlyPlatform: "WooCommerce"`, keeps confirmed WooCommerce stores that show at least one email or social link, and formats both a Slack Block Kit lead card and a flat `crmPayload` JSON object ready for any CRM webhook. Plugins and tracking pixels are in the `installedApps` field. The price is $0.002 per store checked plus $0.00005 per run start; stores on other platforms are left out and not charged.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Run Store Checker Actor (WooCommerce only)**.
2. Edit **Set Target Store Domains** with up to 1,000 domains per run.
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`) or forward `$json.crmPayload` to your HubSpot/Pipedrive/Clay webhook.

---

## Template 6: Bluesky Social Brand & Bio Email Monitor to Slack

**File:** `workflows/06-bluesky-social-brand-monitor.json`  
**Python Starter:** `starters/python/bluesky_social_monitor.py`  
**Featured Actor:** [Bluesky Profiles, Author Feeds & Threads Scraper](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Daily Bluesky Social Brand Monitor & Profile Bio Email Lead Extractor to Slack
- **Category Tags:** `Social Media`, `Brand Monitoring`, `Lead Generation`, `Bluesky`, `Slack`
- **SEO Summary (155 chars):** Monitor Bluesky handles and search queries for high-engagement posts (10+ likes) and profile bio emails, then deliver a formatted digest to Slack.

### Description (Paste into n8n Template Body)
Monitor competitors, creators, and industry voices on Bluesky without OAuth tokens or headless browsers. This workflow calls **Bluesky Profiles, Author Feeds & Threads Scraper** (`potent_armadillo_rf6~bluesky-social-intel-actor`) over the public AT Protocol XRPC API with `includePosts: true`, `excludeReposts: true`, and `minLikes: 10`.

A Code node retains high-engagement posts (`recordType === "post"` with `likeCount >= minLikes`) alongside creator/brand profiles (`recordType === "profile"`) that expose public `extractedEmails` in their bio, then delivers a formatted Slack Block Kit alert.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Run Bluesky Social Intel Actor**.
2. Edit **Set Handles & Monitor Thresholds** with target `handles`, optional `searchQueries`, and `minLikes` (default `10`).
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`).

---

## Template 7: Apple Podcasts Host Outreach Emails to CRM & Slack

**File:** `workflows/07-apple-podcasts-outreach-emails-crm.json`  
**Python Starter:** `starters/python/apple_podcasts_outreach.py`  
**Featured Actor:** [Apple Podcasts Shows, Top Charts & RSS Episodes Scraper](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Apple Podcasts Top Charts & RSS Host Outreach Email Extractor to Google Sheets & Slack
- **Category Tags:** `PR & Outreach`, `Lead Generation`, `Podcasting`, `Google Sheets`, `Slack`
- **SEO Summary (155 chars):** Pull Apple Podcasts top charts and RSS metadata with host outreach emails (`ownerEmail`), upsert into Google Sheets CRM, and summarize in Slack.

### Description (Paste into n8n Template Body)
Build a verified podcast sponsorship or guest-booking outreach pipeline in one click. This workflow calls **Apple Podcasts Shows, Top Charts & RSS Episodes Scraper** (`potent_armadillo_rf6~apple-podcasts-intel-actor`) with `includeTopCharts: true`, `includeRssDetails: true`, and `includeEpisodes: false` so you enrich shows without paying for episode rows.

A Code node filters strictly for `recordType === "show"` records with a non-empty RSS `ownerEmail`, deduplicates on `podcastId`, upserts CRM rows into Google Sheets (`PodcastOutreach`), and posts a summary digest to Slack.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch Apple Podcasts & RSS Details**.
2. Edit **Set Podcast Discovery Inputs** with `country`, `topChartsLimit`, or `searchQueries`.
3. Connect Google Sheets (`REPLACE_WITH_GOOGLE_SHEET_ID`, tab `PodcastOutreach`) and Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`).

---

## Template 11: Y Combinator Hiring Startups to CRM & Google Sheets

**File:** `workflows/11-yc-startups-hiring-leads-crm.json`  
**Python Starter:** `starters/python/yc_startups_leads.py`  
**Featured Actor:** [Y Combinator Companies Scraper](https://apify.com/potent_armadillo_rf6/yc-companies-scraper?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Weekly Y Combinator Hiring Startups Directory Leads to CRM Webhook & Google Sheets
- **Category Tags:** `Sales Intelligence`, `Lead Generation`, `Startups`, `CRM`, `Google Sheets`
- **SEO Summary (155 chars):** Pull actively hiring Y Combinator startups by batch, industry, and team size, exclude nonprofits, rank top companies first, and sync to CRM & Google Sheets.

### Description (Paste into n8n Template Body)
Keep an up-to-date outbound list of actively hiring Y Combinator companies. This workflow calls `potent_armadillo_rf6~yc-companies-scraper` with `dataset: "hiring"`, `onlyHiring: true`, `statuses: ["Active"]`, and `minTeamSize: 5`. Companies removed by a filter are not charged. The price is $0.001 per company delivered plus $0.00005 per run start. A Code node excludes nonprofits, deduplicates on `dedupeKey`, ranks `topCompany` and largest `teamSize` first, pushes `crmPayload` to your CRM webhook, and upserts rows into Google Sheets (`YCHiringStartups`).

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch YC Hiring Startups**.
2. Set `YC_CRM_WEBHOOK_URL` (and optional `YC_CRM_WEBHOOK_SECRET`) in your n8n environment for **Send YC Startup to CRM Webhook**.
3. Connect Google Sheets (`REPLACE_WITH_GOOGLE_SHEET_ID`, tab `YCHiringStartups`) to deduplicate startups by `dedupeKey`.

---

## Template 12: US Federal GovCon Awards Radar to Slack & CRM

**File:** `workflows/12-usaspending-govcon-awards-radar.json`  
**Python Starter:** `starters/python/usaspending_govcon_radar.py`  
**Featured Actor:** [Federal Contract Awards & Expiring Contracts (USAspending)](https://apify.com/potent_armadillo_rf6/federal-contracts-expiring-awards?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Daily US Federal Contracts & GovCon Awards Radar (USASpending.gov) to Slack & CRM
- **Category Tags:** `GovCon`, `Sales Intelligence`, `Lead Generation`, `Slack`, `CRM`
- **SEO Summary (155 chars):** Monitor newly awarded US Federal contracts by NAICS, agency, and dollar threshold, rank by awardAmount, and route GovCon recipient leads to Slack and CRM.

### Description (Paste into n8n Template Body)
Spot prime and subcontracting opportunities as soon as federal contract awards clear USASpending.gov. This workflow queries `potent_armadillo_rf6~federal-contracts-expiring-awards` (in `mode: "awards"`) with `minAwardAmountUsd: 100000` and `awardTypeCodes: ["A", "B", "C", "D"]`, sorts awards by `awardAmount` descending, builds a Slack Block Kit summary with total awarded volume and recipient UEI codes, and forwards `crmPayload` to your CRM webhook. The price is $0.004 per award delivered plus $0.00005 per run start. The same Actor also has an `expiring` mode that lists contracts whose end date is near.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch USASpending GovCon Awards**.
2. Edit **Set GovCon Award Filters** (`keywords`, `naicsCodes`, `agencies`, `lookbackDays`, `minAwardAmountUsd`).
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`) and set `GOVCON_CRM_WEBHOOK_URL` (plus optional `GOVCON_CRM_WEBHOOK_SECRET`) in your n8n environment.

---

## Proof-First Developer Tutorial Drafts

1. [`docs/tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md`](tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md)
2. [`docs/tutorials/02-multi-ats-hiring-radar-greenhouse-workday.md`](tutorials/02-multi-ats-hiring-radar-greenhouse-workday.md)
3. [`docs/tutorials/03-ios-android-low-rating-review-mining.md`](tutorials/03-ios-android-low-rating-review-mining.md)

---

## Community Launch Posts (Dev.to & Reddit)

### Dev.to Article Draft

**Title:** 8 Zero-Browser n8n Workflows for Store Lead Enrichment, Hiring Radars, Review Mining, Bluesky, Podcasts, YC and Federal Contracts

**Body Outline:**
- **The Problem:** Most scraping workflows in n8n rely on brittle headless browsers that hit 403s, burn proxies, and break on DOM changes.
- **The Solution:** Pair n8n with 8 zero-browser, Pay-Per-Event Apify Actors (templates & Python starters at [apify-n8n-templates](https://github.com/randysalars/apify-n8n-templates)):
    1. **Shopify + Klaviyo Lead Enrichment:** [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) reports the platform, apps and tracking pixels, public business emails and sitemap catalog size, without depending on `/products.json`.
    2. **WooCommerce & WordPress Store Leads:** the same [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) with `onlyPlatform: "WooCommerce"` reports theme, plugins, contact emails, social links and sitemap product counts.
    3. **5-Platform ATS Hiring & Salary Radar:** [Career Site Jobs Scraper](https://apify.com/potent_armadillo_rf6/career-site-jobs-scraper?fpr=wn3iw2) reads Greenhouse, Lever, Ashby, Workday and SmartRecruiters boards in one run for one Slack digest.
    4. **Cross-Store 1-2 Star App Review Miner:** Combine [Apple App Store Intel](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) and [Google Play Intel](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) with `reviewsOnly: true` and `maxRating: 2`.
    5. **Bluesky Brand & Bio Email Monitor:** [Bluesky Social Intel](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2) tracks high-engagement posts and bio `extractedEmails`.
    6. **Apple Podcasts Outreach Emails:** [Apple Podcasts Intel](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2) pulls top charts + RSS `ownerEmail` leads into Sheets & Slack.
    7. **Y Combinator Hiring Startups -> CRM & Sheets:** [Y Combinator Companies Scraper](https://apify.com/potent_armadillo_rf6/yc-companies-scraper?fpr=wn3iw2) filters hiring YC startups by batch, industry, and team size.
    8. **US Federal Contract Awards Radar -> Slack & CRM:** [Federal Contract Awards & Expiring Contracts (USAspending)](https://apify.com/potent_armadillo_rf6/federal-contracts-expiring-awards?fpr=wn3iw2) lists USAspending federal awards by NAICS, agency, UEI, and award amount.
- **Try Without Spending Credits:** Clone [randysalars/apify-n8n-templates](https://github.com/randysalars/apify-n8n-templates) and run any Python script with `--dry-run` to inspect exact REST payloads before running live.

### Reddit Post (`r/n8n` / `r/SaaS`)

**Title:** I built 8 import-ready n8n templates + zero-dep Python starters on 8 browserless Apify Actors (Shopify/WooCommerce, 5 ATS job boards, App Reviews, Bluesky, Podcasts, YC, Federal Contracts)

**Body:**
Sharing 8 n8n workflow JSONs (plus 8 zero-dependency Python CLI starters) at [randysalars/apify-n8n-templates](https://github.com/randysalars/apify-n8n-templates) covering 8 browserless Apify Actors, all live on Apify Store:

1. **Shopify + Klaviyo/Gorgias Lead Enrichment -> Google Sheets:** [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2)
2. **Daily Competitor Hiring & Salary Radar -> Slack + Sheets:** [Career Site Jobs Scraper](https://apify.com/potent_armadillo_rf6/career-site-jobs-scraper?fpr=wn3iw2) (Greenhouse, Lever, Ashby, Workday, SmartRecruiters)
3. **Weekly 1-2 Star App Review Pain-Point Miner -> Slack:** [Apple App Store](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) + [Google Play](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2)
4. **WooCommerce & WordPress Store Leads -> Slack / CRM:** [Shopify & WooCommerce Store Checker](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2)
5. **Bluesky Social Brand & Bio Email Monitor -> Slack:** [Bluesky Social Intel](https://apify.com/potent_armadillo_rf6/bluesky-social-intel-actor?fpr=wn3iw2)
6. **Apple Podcasts Outreach Emails -> CRM Sheets + Slack:** [Apple Podcasts Intel](https://apify.com/potent_armadillo_rf6/apple-podcasts-intel-actor?fpr=wn3iw2)
7. **Y Combinator Hiring Startups -> CRM Webhook + Sheets:** [Y Combinator Companies Scraper](https://apify.com/potent_armadillo_rf6/yc-companies-scraper?fpr=wn3iw2)
8. **US Federal Contract Awards Radar -> Slack + CRM:** [Federal Contract Awards & Expiring Contracts (USAspending)](https://apify.com/potent_armadillo_rf6/federal-contracts-expiring-awards?fpr=wn3iw2)

All workflows use standard n8n credential placeholders (no hardcoded tokens) and ship with `--dry-run` Python starters if you prefer running them from cron/CI. Happy to answer questions on the n8n Code nodes or Apify sync payloads!
