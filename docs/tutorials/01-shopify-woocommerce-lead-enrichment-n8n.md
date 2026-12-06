# Enrich Shopify and WooCommerce Store Leads in n8n Without Headless Browsers

Most e-commerce lead scrapers break for the same two reasons: they spin up Playwright for every domain, or they depend on `/products.json` and `/wp-json/wc/store/v1/products`, which stores routinely block with HTTP 403 or 429.

This guide wires n8n (or a zero-dependency Python script) to two HTTP-only Apify Actors that extract platform confirmation, tech stack, public emails, social handles, and XML sitemap catalog counts in seconds:

- [Shopify Store Intel](https://apify.com/potent_armadillo_rf6/shopify-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~shopify-store-intel-actor`, live on Apify Store)
- **WooCommerce & WordPress Store Leads & Tech Stack Intel** (`potent_armadillo_rf6/woocommerce-store-intel-actor`, API ID `potent_armadillo_rf6~woocommerce-store-intel-actor`, *Pending Store Listing* — built, verified, deployed, and PPE-monetized; queued for Apify Store publication; preview samples on [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))

---

## Verified Live Run Benchmarks

All figures below come directly from recorded Apify runs on public storefronts:

| Actor | Test Batch | Runtime | Platform Compute / Usage | Pay-Per-Event Breakdown | Extracted Signals |
| --- | --- | --- | --- | --- | --- |
| Shopify Store Intel (`KWFN4cjA80eQOdPrq`) | `3/3` stores (`www.gymshark.com`, `www.allbirds.com`, `www.ridge.com`) | `9.2s` (`9.187s`) | `$0.000485` total usage (`$0.000255` CU) | `actor-start` (`$0.005`) + 3x `store-enriched` (`$0.005`) + 3x `contact-page-deep-scan` (`$0.002`) | Emails (`press@gymshark.com`, `help@allbirds.com`, `support@ridge.com`), catalog counts (`8,184`, `645`, `2,760`) |
| WooCommerce Store Intel (`qQx1ft7sPqrASJugV`, unmonetized baseline run) | `3/3` stores (`trufru.com`, `lunchconcept.com`, `www.brodo.com`) | `6.629s` | `$0.000311` total usage / `$0.000184` CU (`chargedEventCounts: None`) | Unmonetized baseline (`pricingModel: None`) | Themes (`hello-elementor`, `lunch`, `brodo-2021`), plugins (`Klaviyo`, `Elementor`, `WooPayments`, `Yoast SEO`), catalogs (`117`, `518`) |
| WooCommerce Store Intel (`iskdnWDqU53VaAucu`, PPE run) | `2/2` stores (`www.brodo.com`, `trufru.com`) | `4.176s` | `$0.000335` total usage / `$0.000116` CU | `$0.019` gross PPE (`actor-start: 1`, `store-enriched: 2`, `contact-page-deep-scan: 2`) | Social profiles, plugins, theme, product count (`117`) |

Both Actors filter out non-matching platforms server-side (`onlyShopify: true` / `onlyWooCommerce: true`) before billing `store-enriched`.

---

## Option 1: Import the n8n Templates

### A. Shopify + Klaviyo Lead Enrichment to Google Sheets

Import [`workflows/01-shopify-klaviyo-lead-enrichment-sheets.json`](../../workflows/01-shopify-klaviyo-lead-enrichment-sheets.json):

1. Read domains from Google Sheets (`InputDomains` tab, `domain` column).
2. Batch 50 domains per HTTP Request to:
   ```text
   POST https://api.apify.com/v2/acts/potent_armadillo_rf6~shopify-store-intel-actor/run-sync-get-dataset-items?timeout=120
   ```
3. Gate rows with an **IF** node (`isShopify === true` AND (`emails.length > 0` OR `installedApps` includes `Klaviyo`, `Gorgias`, or `Recharge`)).
4. Upsert normalized leads into `EnrichedLeads` matched on `domain`.

### B. WooCommerce & WordPress Leads to Slack / CRM

Import [`workflows/04-woocommerce-wordpress-store-leads-crm.json`](../../workflows/04-woocommerce-wordpress-store-leads-crm.json):

1. Trigger manually or every Monday at 07:30.
2. POST prospect domains to:
   ```json
   {
     "stores": ["trufru.com", "www.brodo.com", "lunchconcept.com"],
     "checkContactPages": true,
     "checkSitemap": true,
     "checkWpJson": true,
     "checkStoreApiProducts": false,
     "onlyWooCommerce": true,
     "maxConcurrency": 4
   }
   ```
   Endpoint:
   ```text
   POST https://api.apify.com/v2/acts/potent_armadillo_rf6~woocommerce-store-intel-actor/run-sync-get-dataset-items?timeout=120
   ```
3. Filter rows where `isWooCommerce === true` and `emails.length > 0 || Object.keys(socialLinks).length > 0`.
4. Format both `slackBlocks` (sent to Slack) and a flat `crmPayload` object you can forward directly to HubSpot, Pipedrive, or Clay via webhook.

---

## Option 2: Run the Zero-Dependency Python Starters

Both scripts use only the Python 3 standard library and support `--dry-run` so you can verify exact payloads with zero Apify spend:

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

- **Resilient catalog sizing:** When `/products.json` or `/wp-json/wc/store/v1/products` returns 403, the Actors fall back to `/sitemap.xml`, `/sitemap_index.xml`, and `/wp-sitemap.xml` child product and category sitemaps.
- **1-hop contact discovery:** If a homepage lacks an email or phone, `checkContactPages: true` checks only the discovered same-host `/contact`, `/contact-us`, `/pages/contact`, or `/about` URL instead of crawling the entire site.
- **Clean credential handling:** All workflows expect an n8n `httpHeaderAuth` credential (`Authorization: Bearer YOUR_APIFY_TOKEN`) with zero hardcoded secrets.

---

**Prefer weekly pre-built CSV/JSON exports or a REST API?**  
Explore live JSON/CSV samples, download the OpenAPI 3.1 spec, or subscribe to weekly B2B data feeds at the [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev).
