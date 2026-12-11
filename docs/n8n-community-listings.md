# n8n Community Templates & Launch Publishing Kit

Ready-to-paste copy for submitting all 13 workflows to the [official n8n Templates library](https://n8n.io/workflows) plus Dev.to, Hashnode, and Reddit launch posts covering all 15 Apify Actors.

> Note on Apify Store Publication Status: 10 Actors are **Live on Apify Store** (`shopify-store-intel-actor`, `ats-jobs-intel-actor`, `workday-smartrecruiters-ats-actor`, `app-store-intel-actor`, `google-play-intel-actor`, `hacker-news-intel-actor`, `sec-form-d-intel-actor`, `github-repo-intel-actor`, `usaspending-contracts-intel-actor`, and `package-registry-intel-actor`). The remaining 5 Actors (`woocommerce-store-intel-actor`, `bluesky-social-intel-actor`, `apple-podcasts-intel-actor`, `steam-games-intel-actor`, and `yc-companies-intel-actor`) are **Deployed & PPE-monetized; Pending Store Listing** (queued for Apify Store publication). Do not link or announce those 5 pending Actors as public Store listings until publication completes; reference their slugs (`potent_armadillo_rf6/<slug>`) or [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev).

> Tip: Before publishing links publicly, run `python3 scripts/apply_affiliate.py --code YOUR_FPR_CODE` to inject `?fpr=YOUR_FPR_CODE` across `README.md`, `workflows/*.json`, `starters/python/*.py`, and `docs/**/*.md`.

---

## Template 1: Shopify + Klaviyo B2B Lead Enrichment to Google Sheets

**File:** `workflows/01-shopify-klaviyo-lead-enrichment-sheets.json`  
**Python Starter:** `starters/python/enrich_shopify_leads.py`  
**Featured Actor:** [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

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
- [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*
- [Workday & SmartRecruiters Enterprise ATS Jobs](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) *(Live on Apify Store)*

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
**Featured Actor:** WooCommerce & WordPress Store Leads & Tech Stack Intel (`potent_armadillo_rf6/woocommerce-store-intel-actor`, *Deployed & PPE-monetized; Pending Store Listing* — [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))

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
**Featured Actor:** [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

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

## Template 6: Bluesky Social Brand & Bio Email Monitor to Slack

**File:** `workflows/06-bluesky-social-brand-monitor.json`  
**Python Starter:** `starters/python/bluesky_social_monitor.py`  
**Featured Actor:** Bluesky Profiles, Author Feeds & Threads Scraper (`potent_armadillo_rf6/bluesky-social-intel-actor`, *Deployed & PPE-monetized; Pending Store Listing* — [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))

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
**Featured Actor:** Apple Podcasts Shows, Top Charts & RSS Episodes Scraper (`potent_armadillo_rf6/apple-podcasts-intel-actor`, *Deployed & PPE-monetized; Pending Store Listing* — [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))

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

## Template 8: Steam Deals & High-Player Count Tracker to Slack / Discord

**File:** `workflows/08-steam-deals-player-count-tracker.json`  
**Python Starter:** `starters/python/steam_deals_tracker.py`  
**Featured Actor:** Steam Games, Pricing, Deals & Live Player Counts Scraper (`potent_armadillo_rf6/steam-games-intel-actor`, *Deployed & PPE-monetized; Pending Store Listing* — [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))

### n8n Listing Metadata
- **Title:** Daily Steam Deals & Live Concurrent Player Count Tracker (30%+ Off & 1,000+ Players) to Slack/Discord
- **Category Tags:** `Gaming`, `Price Monitoring`, `Market Research`, `Slack`, `Discord`
- **SEO Summary (155 chars):** Track Steam featured deals (30%+ discount) combined with live concurrent player counts (`1,000+` players) and alert Slack or Discord daily.

### Description (Paste into n8n Template Body)
Filter Steam sales noise down to actively played hits. Every morning at 10:00, this workflow calls **Steam Games, Pricing, Deals & Live Player Counts Scraper** (`potent_armadillo_rf6~steam-games-intel-actor`) with `featuredLists: ["specials", "top_sellers"]`, `onlyDiscounted: true`, `minDiscountPercent: 30`, and `includePlayerCount: true`.

A Code node filters for games with `currentPlayers >= 1000`, sorts by live concurrent player count descending, and outputs both Slack Block Kit blocks and a ready-to-send `discordPayload` (`{ content }`) for Discord alerts.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch Steam Deals & Player Counts**.
2. Edit **Set Steam Deal Filters** to adjust `featuredLists`, `minDiscountPercent`, `minCurrentPlayers`, or `country`.
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`) or wire `$json.discordPayload` to a Discord node.

---

## Template 9: SEC Form D Funded Startups to CRM & Webhook

**File:** `workflows/09-sec-form-d-funded-startups-crm-n8n.json`  
**Python Starter:** `starters/python/sec_form_d_funding_radar.py`  
**Featured Actor:** [SEC Form D Startup Funding & Private Raises Intel](https://apify.com/potent_armadillo_rf6/sec-form-d-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Daily SEC Form D Funded Startups Radar (Non-Pooled Tech, Biotech & SaaS Raises) to CRM Webhook & Google Sheets
- **Category Tags:** `Sales Intelligence`, `Venture Capital`, `Lead Generation`, `CRM`, `Google Sheets`
- **SEO Summary (155 chars):** Track recent SEC EDGAR Form D private raises ($250K+ sold), exclude pooled funds server-side, extract executive contacts, and push to CRM or Google Sheets.

### Description (Paste into n8n Template Body)
Spot newly funded startups the morning after their SEC Form D filing lands. This workflow calls `potent_armadillo_rf6~sec-form-d-intel-actor` with `excludePooledFunds: true` and `minAmountSoldUsd: 250000` so hedge/PE funds and tiny filings are excluded server-side before billing. A Code node filters Technology, Biotechnology, Health Care, and SaaS issuers, extracts `leadContactName` and `edgarFilingUrl`, and maps a flat `crmPayload` for webhook delivery plus Google Sheets archiving (`FormDFundedStartups`).

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch SEC Form D Filings**.
2. Set `CRM_WEBHOOK_URL` (and optional `CRM_WEBHOOK_SECRET`) in your n8n environment for **Send Funded Startup to CRM Webhook**.
3. Optionally connect Google Sheets (`REPLACE_WITH_GOOGLE_SHEET_ID`, tab `FormDFundedStartups`) to deduplicate filings by `dedupeKey`.

---

## Template 10: GitHub Rising Repos & Maintainer Leads Router

**File:** `workflows/10-github-rising-repos-maintainer-leads-n8n.json`  
**Python Starter:** `starters/python/github_rising_repos_leads.py`  
**Featured Actor:** [GitHub Trending, Repos & Maintainer Leads Intel](https://apify.com/potent_armadillo_rf6/github-repo-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Daily GitHub Rising Repos & Maintainer Leads Router (`starsPerDay` Velocity) to Slack & CRM
- **Category Tags:** `Developer Tools`, `Lead Generation`, `GitHub`, `Slack`, `CRM`
- **SEO Summary (155 chars):** Discover fast-growing GitHub repos ranked by starsPerDay, enrich maintainer emails and X handles, and route hot DevTools leads to Slack and CRM.

### Description (Paste into n8n Template Body)
Identify breakout developer tools and AI/MCP projects before they hit mainstream newsletters. This workflow queries `potent_armadillo_rf6~github-repo-intel-actor` with `includeMaintainerProfile: true`, ranks repositories by `starsPerDay` descending, flags hot DevTools leads (`starsPerDay >= minStarsPerDay` with maintainer contact or DevTools/AI/MCP/SDK signals), posts a formatted Slack Block Kit digest, and forwards `crmPayload` to your CRM webhook.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch Rising GitHub Repos & Maintainers**.
2. Edit **Set GitHub Rising Repo Filters** (`queries`, `createdWithinDays`, `minStars`, `minStarsPerDay`).
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`) and set `DEVTOOLS_CRM_WEBHOOK_URL` (plus optional `DEVTOOLS_CRM_WEBHOOK_SECRET`) in your n8n environment.

---

## Template 11: Y Combinator Hiring Startups to CRM & Google Sheets

**File:** `workflows/11-yc-startups-hiring-leads-crm.json`  
**Python Starter:** `starters/python/yc_startups_leads.py`  
**Featured Actor:** Y Combinator Startups & Hiring Directory Intel (`potent_armadillo_rf6/yc-companies-intel-actor`, *Deployed & PPE-monetized; Pending Store Listing* — [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))

### n8n Listing Metadata
- **Title:** Weekly Y Combinator Hiring Startups Directory Leads to CRM Webhook & Google Sheets
- **Category Tags:** `Sales Intelligence`, `Lead Generation`, `Startups`, `CRM`, `Google Sheets`
- **SEO Summary (155 chars):** Pull actively hiring Y Combinator startups by batch, industry, and team size, exclude nonprofits, rank top companies first, and sync to CRM & Google Sheets.

### Description (Paste into n8n Template Body)
Keep an up-to-date outbound list of actively hiring Y Combinator companies. This workflow calls `potent_armadillo_rf6~yc-companies-intel-actor` with `onlyHiring: true`, `statuses: ["Active"]`, and `minTeamSize: 5` so non-hiring or solo entries are filtered server-side before billing. A Code node excludes nonprofits, deduplicates on `dedupeKey`, ranks `topCompany` and largest `teamSize` first, pushes `crmPayload` to your CRM webhook, and upserts rows into Google Sheets (`YCHiringStartups`).

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch YC Hiring Startups**.
2. Set `YC_CRM_WEBHOOK_URL` (and optional `YC_CRM_WEBHOOK_SECRET`) in your n8n environment for **Send YC Startup to CRM Webhook**.
3. Connect Google Sheets (`REPLACE_WITH_GOOGLE_SHEET_ID`, tab `YCHiringStartups`) to deduplicate startups by `dedupeKey`.

---

## Template 12: US Federal GovCon Awards Radar to Slack & CRM

**File:** `workflows/12-usaspending-govcon-awards-radar.json`  
**Python Starter:** `starters/python/usaspending_govcon_radar.py`  
**Featured Actor:** [US Federal Contracts & GovCon Awards Intel](https://apify.com/potent_armadillo_rf6/usaspending-contracts-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Daily US Federal Contracts & GovCon Awards Radar (USASpending.gov) to Slack & CRM
- **Category Tags:** `GovCon`, `Sales Intelligence`, `Lead Generation`, `Slack`, `CRM`
- **SEO Summary (155 chars):** Monitor newly awarded US Federal contracts by NAICS, agency, and dollar threshold, rank by awardAmount, and route GovCon recipient leads to Slack and CRM.

### Description (Paste into n8n Template Body)
Spot prime and subcontracting opportunities as soon as federal contract awards clear USASpending.gov. This workflow queries `potent_armadillo_rf6~usaspending-contracts-intel-actor` with `minAwardAmountUsd: 100000` and `awardTypeCodes: ["A", "B", "C", "D"]`, sorts awards by `awardAmount` descending, builds a Slack Block Kit summary with total awarded volume and recipient UEI codes, and forwards `crmPayload` to your CRM webhook.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch USASpending GovCon Awards**.
2. Edit **Set GovCon Award Filters** (`keywords`, `naicsCodes`, `agencies`, `lookbackDays`, `minAwardAmountUsd`).
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`) and set `GOVCON_CRM_WEBHOOK_URL` (plus optional `GOVCON_CRM_WEBHOOK_SECRET`) in your n8n environment.

---

## Template 13: npm & PyPI Package Adoption & Maintainer Leads

**File:** `workflows/13-npm-pypi-package-adoption-leads.json`  
**Python Starter:** `starters/python/package_adoption_leads.py`  
**Featured Actor:** [npm & PyPI Package Adoption & Maintainer Intel](https://apify.com/potent_armadillo_rf6/package-registry-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

### n8n Listing Metadata
- **Title:** Weekly npm & PyPI Package Adoption & Maintainer Leads Router (`weeklyDownloads`) to Slack & CRM
- **Category Tags:** `Developer Tools`, `Lead Generation`, `Open Source`, `Slack`, `CRM`
- **SEO Summary (155 chars):** Track fast-growing npm and PyPI packages by weeklyDownloads, extract leadMaintainerEmail and repo URLs, and route qualified DevTools leads to Slack & CRM.

### Description (Paste into n8n Template Body)
Discover high-velocity open-source SDKs and CLI maintainers across both npm and PyPI. This workflow queries `potent_armadillo_rf6~package-registry-intel-actor` with `minWeeklyDownloads: 10000` and `includeDownloadStats: true`, ranks packages by `weeklyDownloads` descending, gates on qualified maintainer leads (`leadMaintainerEmail` or `repositoryUrl`), posts a Slack Block Kit digest, and forwards `crmPayload` to your CRM webhook.

### Setup Steps
1. Attach your Apify **HTTP Header Auth** credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) to **Fetch npm & PyPI Package Intel**.
2. Edit **Set Package Registry Filters** (`npmQueries`, `npmPackages`, `pypiPackages`, `minWeeklyDownloads`).
3. Connect Slack (`REPLACE_WITH_SLACK_CHANNEL_ID`) and set `PACKAGES_CRM_WEBHOOK_URL` (plus optional `PACKAGES_CRM_WEBHOOK_SECRET`) in your n8n environment.

---

## Proof-First Developer Tutorial Drafts

1. [`docs/tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md`](tutorials/01-shopify-woocommerce-lead-enrichment-n8n.md)
2. [`docs/tutorials/02-multi-ats-hiring-radar-greenhouse-workday-hn.md`](tutorials/02-multi-ats-hiring-radar-greenhouse-workday-hn.md)
3. [`docs/tutorials/03-ios-android-low-rating-review-mining.md`](tutorials/03-ios-android-low-rating-review-mining.md)

---

## Community Launch Posts (Dev.to & Reddit)

### Dev.to Article Draft

**Title:** 13 Zero-Browser n8n Workflows for Lead Enrichment, Hiring Radars, Review Mining, SEC Form D, YC, GovCon, GitHub & Package Intel

**Body Outline:**
- **The Problem:** Most scraping workflows in n8n rely on brittle headless browsers that hit 403s, burn proxies, and break on DOM changes.
- **The Solution:** Pair n8n with 15 zero-browser, Pay-Per-Event JSON APIs on Apify (templates & Python starters at [apify-n8n-templates](https://github.com/randysalars/apify-n8n-templates); live JSON/CSV samples on [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev)):
  - *Live on Apify Store (10 Actors):*
    1. **Shopify + Klaviyo Lead Enrichment:** [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) detects 24 e-commerce apps, contact emails, and sitemap catalog counts even when `/products.json` is blocked.
    2. **5-Platform ATS Hiring & Salary Radar:** Combine [Greenhouse/Lever/Ashby](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) and [Workday/SmartRecruiters](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) into one normalized Slack digest.
    3. **Cross-Store 1-2 Star App Review Miner:** Combine [Apple App Store Intel](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) and [Google Play Intel](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) with `reviewsOnly: true` and `maxRating: 2`.
    4. **Hacker News Who's Hiring Remote Radar:** [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) filters remote hiring posts by tech keywords and disclosed compensation.
    5. **SEC Form D Funded Startups -> CRM / Webhook:** [SEC Form D Startup Funding & Private Raises Intel](https://apify.com/potent_armadillo_rf6/sec-form-d-intel-actor?fpr=wn3iw2) tracks non-pooled Tech/Biotech/Healthcare/SaaS raises ($250K+ sold) with executive contacts.
    6. **GitHub Rising Repos & Maintainer Leads:** [GitHub Trending, Repos & Maintainer Leads Intel](https://apify.com/potent_armadillo_rf6/github-repo-intel-actor?fpr=wn3iw2) ranks breakout repositories by `starsPerDay` and enriches maintainer emails and X handles.
    7. **US Federal GovCon Awards Radar -> Slack & CRM:** [US Federal Contracts & GovCon Awards Intel](https://apify.com/potent_armadillo_rf6/usaspending-contracts-intel-actor?fpr=wn3iw2) tracks USASpending federal awards by NAICS, agency, UEI, and award amount.
    8. **npm & PyPI Package Adoption & Maintainer Leads:** [npm & PyPI Package Adoption & Maintainer Intel](https://apify.com/potent_armadillo_rf6/package-registry-intel-actor?fpr=wn3iw2) ranks fast-growing npm and PyPI packages by `weeklyDownloads` with maintainer contacts.
  - *Deployed & PPE-monetized; Pending Store Listing (5 Actors):*
    9. **WooCommerce & WordPress Store Leads:** `potent_armadillo_rf6/woocommerce-store-intel-actor` *(Pending Store Listing)* extracts themes, plugins, contact emails, social links, and sitemap product counts.
    10. **Bluesky Brand & Bio Email Monitor:** `potent_armadillo_rf6/bluesky-social-intel-actor` *(Pending Store Listing)* tracks high-engagement posts and bio `extractedEmails`.
    11. **Apple Podcasts Outreach Emails:** `potent_armadillo_rf6/apple-podcasts-intel-actor` *(Pending Store Listing)* pulls top charts + RSS `ownerEmail` leads into Sheets & Slack.
    12. **Steam Deals & Live Player Count Tracker:** `potent_armadillo_rf6/steam-games-intel-actor` *(Pending Store Listing)* pairs `30%+` discounts with `1,000+` concurrent players.
    13. **Y Combinator Hiring Startups -> CRM & Sheets:** `potent_armadillo_rf6/yc-companies-intel-actor` *(Pending Store Listing)* filters active hiring YC startups by batch, industry, and team size.
- **Try Without Spending Credits:** Clone [randysalars/apify-n8n-templates](https://github.com/randysalars/apify-n8n-templates) and run any Python script with `--dry-run` to inspect exact REST payloads before running live, or explore samples at [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev).

### Reddit Post (`r/n8n` / `r/SaaS`)

**Title:** I built 13 import-ready n8n templates + zero-dep Python starters across 15 browserless data pipelines (Shopify/WooCommerce, 5-ATS + HN, App Reviews, Bluesky, Podcasts, Steam, SEC Form D, YC, GovCon, GitHub, npm/PyPI)

**Body:**
Sharing 13 production n8n workflow JSONs (plus 13 zero-dependency Python CLI starters) at [randysalars/apify-n8n-templates](https://github.com/randysalars/apify-n8n-templates) covering 15 browserless Apify Actors (10 live on Apify Store, and 5 deployed & PPE-monetized with Pending Store Listing; live JSON/CSV samples on [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev)):

1. **Shopify + Klaviyo/Gorgias Lead Enrichment -> Google Sheets:** [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*
2. **Daily Competitor Hiring & Salary Radar -> Slack + Sheets:** [Greenhouse/Lever/Ashby](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) + [Workday/SmartRecruiters](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) *(Live on Apify Store)*
3. **Weekly 1-2 Star App Review Pain-Point Miner -> Slack:** [Apple App Store](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) + [Google Play](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*
4. **WooCommerce & WordPress Store Leads -> Slack / CRM:** `potent_armadillo_rf6/woocommerce-store-intel-actor` *(Deployed & PPE-monetized; Pending Store Listing)*
5. **Hacker News Who's Hiring Remote Radar -> Slack + Sheets:** [Hacker News Intel](https://apify.com/potent_armadillo_rf6/hacker-news-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*
6. **Bluesky Social Brand & Bio Email Monitor -> Slack:** `potent_armadillo_rf6/bluesky-social-intel-actor` *(Deployed & PPE-monetized; Pending Store Listing)*
7. **Apple Podcasts Outreach Emails -> CRM Sheets + Slack:** `potent_armadillo_rf6/apple-podcasts-intel-actor` *(Deployed & PPE-monetized; Pending Store Listing)*
8. **Steam Deals & Live Player Count Tracker -> Slack / Discord:** `potent_armadillo_rf6/steam-games-intel-actor` *(Deployed & PPE-monetized; Pending Store Listing)*
9. **SEC Form D Funded Startups -> CRM / Webhook + Sheets:** [SEC Form D Startup Funding & Private Raises Intel](https://apify.com/potent_armadillo_rf6/sec-form-d-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*
10. **GitHub Rising Repos & Maintainer Leads -> Slack + CRM:** [GitHub Trending, Repos & Maintainer Leads Intel](https://apify.com/potent_armadillo_rf6/github-repo-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*
11. **Y Combinator Hiring Startups -> CRM Webhook + Sheets:** `potent_armadillo_rf6/yc-companies-intel-actor` *(Deployed & PPE-monetized; Pending Store Listing)*
12. **US Federal GovCon Awards Radar -> Slack + CRM:** [US Federal Contracts & GovCon Awards Intel](https://apify.com/potent_armadillo_rf6/usaspending-contracts-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*
13. **npm & PyPI Package Adoption & Maintainer Leads -> Slack + CRM:** [npm & PyPI Package Adoption & Maintainer Intel](https://apify.com/potent_armadillo_rf6/package-registry-intel-actor?fpr=wn3iw2) *(Live on Apify Store)*

All workflows use standard n8n credential placeholders (no hardcoded tokens) and ship with `--dry-run` Python starters if you prefer running them from cron/CI. Happy to answer questions on the n8n Code nodes or Apify sync payloads!
