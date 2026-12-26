# Enrich Shopify and WooCommerce Store Leads in n8n Without Headless Browsers

Most e-commerce lead scrapers break for the same two reasons: they start a browser for every domain, or they depend on `/products.json` and `/wp-json/wc/store/v1/products`, which stores often block with HTTP 403 or 429.

This guide wires n8n (or a zero-dependency Python script) to one HTTP-only Apify Actor. You give it store domains. It returns one row per store with the platform, apps and tracking pixels, public business emails and phones, social links and catalog size:

- [Shopify & WooCommerce Store Checker: Apps, Tech Stack & Emails](https://apify.com/potent_armadillo_rf6/ecommerce-store-checker?fpr=wn3iw2) (`potent_armadillo_rf6~ecommerce-store-checker`, live on Apify Store)

> **Renamed on December 26, 2026.** This Actor was called `shopify-store-intel-actor`. The separate `woocommerce-store-intel-actor` was merged into it. One Actor now checks both kinds of store, and the WooCommerce output field `installedPlugins` is now `installedApps`.

---

## Price

- `$0.002` for each store checked.
- `$0.00005` for each run started.
- Stores that cannot be reached are free. Stores left out by `onlyPlatform` are not charged.

Example: 500 stores cost about `$1.00`.

---

## Input

| Field | What it does | Default |
| --- | --- | --- |
| `stores` | Store domains or URLs. Up to 1,000 per run. | (required) |
| `onlyPlatform` | Keep only stores on one platform: `Shopify`, `WooCommerce`, `WordPress`, `BigCommerce`, `Magento`, `Squarespace` or `Wix`. | `any` |
| `checkContactPages` | When the home page shows no email or phone, also read the store's contact or about page. | `true` |
| `checkSitemap` | Read the public sitemap to estimate catalog size. | `true` |
| `checkProductSample` | For Shopify and WooCommerce, read a small public product sample for titles and price range. | `false` |
| `maxConcurrency` | Stores checked at the same time, 1 to 10. | `4` |

The fields these templates use from each row: `domain`, `platform`, `isShopify`, `isWooCommerce`, `isWordPress`, `brandName`, `emails`, `phones`, `socialLinks`, `installedApps`, `themeName`, `myshopifyDomain`, `contactPageUrl`, `estimatedProductCount`, `estimatedCollectionCount` and `currency`.

---

## Option 1: Import the n8n Templates

### A. Shopify + Klaviyo Lead Enrichment to Google Sheets

Import [`workflows/01-shopify-klaviyo-lead-enrichment-sheets.json`](../../workflows/01-shopify-klaviyo-lead-enrichment-sheets.json):

1. Read domains from Google Sheets (`InputDomains` tab, `domain` column).
2. Batch 50 domains per HTTP Request, with `onlyPlatform: "Shopify"`, to:
   ```text
   POST https://api.apify.com/v2/acts/potent_armadillo_rf6~ecommerce-store-checker/run-sync-get-dataset-items?timeout=120
   ```
3. Gate rows with an **IF** node (`isShopify === true` AND (`emails.length > 0` OR `installedApps` includes `Klaviyo`, `Gorgias`, or `Recharge`)).
4. Upsert normalized leads into `EnrichedLeads` matched on `domain`.

### B. WooCommerce & WordPress Leads to Slack / CRM

Import [`workflows/04-woocommerce-wordpress-store-leads-crm.json`](../../workflows/04-woocommerce-wordpress-store-leads-crm.json):

1. Trigger manually or every Monday at 07:30.
2. POST prospect domains:
   ```json
   {
     "stores": ["trufru.com", "www.brodo.com", "lunchconcept.com"],
     "checkContactPages": true,
     "checkSitemap": true,
     "checkProductSample": false,
     "onlyPlatform": "WooCommerce",
     "maxConcurrency": 4
   }
   ```
   Endpoint:
   ```text
   POST https://api.apify.com/v2/acts/potent_armadillo_rf6~ecommerce-store-checker/run-sync-get-dataset-items?timeout=120
   ```
3. Filter rows where `isWooCommerce === true` and `emails.length > 0 || Object.keys(socialLinks).length > 0`.
4. Format both `slackBlocks` (sent to Slack) and a flat `crmPayload` object you can forward to HubSpot, Pipedrive, or Clay via webhook. Plugins are in `installedApps`.

---

## Option 2: Run the Zero-Dependency Python Starters

Both scripts use only the Python 3 standard library and support `--dry-run`, so you can check the exact request with no Apify spend:

```bash
# Preview exact HTTP endpoints and payloads
python3 starters/python/enrich_shopify_leads.py --dry-run
python3 starters/python/woocommerce_store_leads.py --dry-run

# Run live enrichment to CSV
export APIFY_TOKEN="your_apify_api_token"
python3 starters/python/enrich_shopify_leads.py --stores allbirds.com gymshark.com ridge.com --output shopify_leads.csv
python3 starters/python/woocommerce_store_leads.py --stores trufru.com www.brodo.com lunchconcept.com --output woo_leads.csv
```

---

## Why Sitemap + HTML Beats `/products.json` Scraping

- **Catalog size from the sitemap:** `estimatedProductCount` and `estimatedCollectionCount` come from the store's public sitemap, so they do not depend on product endpoints that stores block.
- **One extra page for contacts:** If the home page shows no email or phone, `checkContactPages: true` reads the store's own contact or about page. It does not crawl the whole site.
- **Clean credential handling:** All workflows expect an n8n `httpHeaderAuth` credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) with zero hardcoded secrets.

---

**Prefer weekly pre-built CSV/JSON exports or a REST API?**  
Explore live JSON/CSV samples, download the OpenAPI 3.1 spec, or subscribe to weekly B2B data feeds at the [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev).
