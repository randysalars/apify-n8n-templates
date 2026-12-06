# Mine 1-Star and 2-Star iOS & Android App Reviews Without Headless Browsers

Product and growth teams use competitor 1-star and 2-star reviews to spot onboarding friction, pricing backlash, and crash regressions before prospects churn. Scraping Google Play or Apple App Store pages with headless browsers is slow, brittle, and expensive to proxy.

This pipeline pulls filtered low-rating reviews directly via JSON APIs using two Pay-Per-Event Apify Store Actors:

- [Apple App Store Apps, Reviews & Charts](https://apify.com/potent_armadillo_rf6/app-store-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~app-store-intel-actor`)
- [Google Play Store Apps, Search & Reviews](https://apify.com/potent_armadillo_rf6/google-play-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~google-play-intel-actor`)

---

## Verified Live Run Benchmarks

| Actor | Run ID | Run Config & Scope | Runtime | Platform Compute / Usage | Pay-Per-Event Schedule |
| --- | --- | --- | --- | --- | --- |
| Apple App Store Intel | `ySF8MNNPPrwQcYh4D` | `reviewsOnly: false`, `maxRating: 5` (`2` apps + `10` reviews, `12` items total) | `3.765s` | `$0.000374` total usage | `$0.005` `actor-start` + `$0.002` per `app-scraped` + `$0.0005` per `review-scraped` (setting `reviewsOnly: true` skips `app-scraped` charges per the Actor code) |
| Google Play Intel | `CLvzThZaR1KfteqRg` | `reviewsOnly: false`, `maxRating: 5` (`2` apps + `10` reviews, `12` items total) | `3.454s` | `$0.000367` total usage | `$0.005` `actor-start` + `$0.002` per `app-scraped` + `$0.0005` per `review-scraped` (setting `reviewsOnly: true` skips `app-scraped` charges per the Actor code) |

Because both Actors filter `reviewsOnly: true`, `minRating: 1`, and `maxRating: 2` **server-side before dataset push**, 3-to-5 star reviews never trigger `review-scraped` charges.

---

## Import the n8n Weekly Pain-Point Miner

Import [`workflows/03-ios-android-competitor-1star-review-painpoint-miner.json`](../../workflows/03-ios-android-competitor-1star-review-painpoint-miner.json):

1. **Set Competitor App IDs:** Supply numeric iOS Track IDs (e.g., `389801252`, `6448311069`) and Android package IDs (`com.whatsapp`, `com.openai.chatgpt`).
2. **Parallel Sync Requests:**
   - iOS POST to `potent_armadillo_rf6~app-store-intel-actor/run-sync-get-dataset-items` with:
     ```json
     {
       "apps": ["389801252", "6448311069"],
       "countries": ["us"],
       "reviewsOnly": true,
       "minRating": 1,
       "maxRating": 2,
       "maxReviewsPerApp": 50,
       "reviewSort": "mostrecent"
     }
     ```
   - Android POST to `potent_armadillo_rf6~google-play-intel-actor/run-sync-get-dataset-items` with `language: "en"`, `reviewsOnly: true`, `minRating: 1`, `maxRating: 2`, `reviewSort: "newest"`.
3. **Theme Tagging & Deduplication:** The Code node merges both streams, deduplicates by `${platform}:${appId}:${reviewId}`, and tags five complaint buckets:
   - `Crashes & Stability`
   - `Auth & Login Friction`
   - `Pricing & Billing`
   - `Performance & Battery`
   - `Support & Moderation`
4. **Slack Digest + Optional LLM Clustering:** Sends a formatted Slack summary and exposes `{{$json.llmPromptInput}}` (top 40 excerpts) if you drop an OpenAI, Anthropic, or Gemini node in front of Slack.

---

## Run via Zero-Dependency Python CLI

```bash
# Inspect endpoints and payloads with zero Apify spend
python3 starters/python/mine_app_review_painpoints.py --dry-run

# Export 1-2 star reviews and tagged complaint themes to CSV
export APIFY_TOKEN="your_apify_api_token"
python3 starters/python/mine_app_review_painpoints.py \
  --ios-apps 389801252 6448311069 \
  --android-apps com.whatsapp com.openai.chatgpt \
  --countries us \
  --max-rating 2 \
  --max-reviews 50 \
  --output painpoints.csv
```

---

**Prefer weekly pre-built CSV/JSON exports or a REST API?**  
Explore live JSON/CSV samples, download the OpenAPI 3.1 spec, or subscribe to weekly B2B data feeds at the [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev).
