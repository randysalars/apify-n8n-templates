# Build a Multi-ATS + Hacker News Hiring Radar in n8n (Greenhouse, Lever, Ashby, Workday, SmartRecruiters, HN)

Tracking competitor hiring or remote engineering openings across fragmented career sites usually breaks on Workday pagination and messy free-form Hacker News comments.

This setup combines three browserless Apify Actors into two ready-to-import n8n workflows and two zero-dependency Python CLIs:

- [Greenhouse, Lever & Ashby ATS Jobs](https://apify.com/potent_armadillo_rf6/ats-jobs-intel-actor?fpr=wn3iw2) (`potent_armadillo_rf6~ats-jobs-intel-actor`, live on Apify Store)
- [Workday & SmartRecruiters Enterprise ATS Jobs](https://apify.com/potent_armadillo_rf6/workday-smartrecruiters-ats-actor?fpr=wn3iw2) (`potent_armadillo_rf6~workday-smartrecruiters-ats-actor`, live on Apify Store)
- **Hacker News Intel** (`potent_armadillo_rf6/hacker-news-intel-actor`, API ID `potent_armadillo_rf6~hacker-news-intel-actor`, *Pending Store Listing* — built, verified, deployed, and PPE-monetized; queued for Apify Store publication; preview samples on [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev))

---

## Verified Live Run Benchmarks

| Actor | Target Scope | Runtime | Platform Compute / Usage | Extracted Fields |
| --- | --- | --- | --- | --- |
| Greenhouse, Lever & Ashby ATS (`VtHX5nbecyIjE82pX`) | 3 boards (`stripe` on Greenhouse, `openai` on Ashby, `palantir` on Lever; `15` items total) | `4.295s` | `$0.000408` total usage | `company`, `ats`, `jobId`, `title`, `location`, `isRemote`, `salaryMin`, `salaryMax`, `salaryCurrency`, `applyUrl` |
| Workday & SmartRecruiters (`dfMm7gOO8SCJdHwsa`) | `4/4` enterprise boards (`Nvidia` `wd5`, `Salesforce` `wd12`, `Bosch Group` & `Equinox` on SmartRecruiters) | `8.0s` (`7.978s`) | `$0.000502` total usage (`$0.000222` CU; PPE `1x actor-start` `$0.005` + `12x job-scraped` `$0.0015` = `$0.023`) | Normalized job titles, departments, countries, `isRemote`, `postedOn`, `salaryMin`/`salaryMax`, `applyUrl` |

---

## Workflow A: Daily 5-Platform ATS Hiring & Salary Radar

Import [`workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json`](../../workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json):

1. **Schedule Trigger:** Runs daily at `08:00`.
2. **Parallel HTTP Requests:**
   - Calls `potent_armadillo_rf6~ats-jobs-intel-actor/run-sync-get-dataset-items` with startup slugs (`stripe`, `openai`, `linear`).
   - Calls `potent_armadillo_rf6~workday-smartrecruiters-ats-actor/run-sync-get-dataset-items` with Workday career URLs (`nvidia.wd5.myworkdayjobs.com`, `salesforce.wd12.myworkdayjobs.com`) and SmartRecruiters slugs (`BoschGroup`, `Equinox`).
3. **Merge & Normalize:** Deduplicates by `${ats}:${company}:${jobId}`, formats salary bands, and sorts roles with disclosed compensation first.
4. **Dual Output:** Sends a Block Kit digest to Slack and upserts every role to the `HiringArchive` tab in Google Sheets.

---

## Workflow B: Hacker News Who's Hiring Remote Radar

Import [`workflows/05-hacker-news-whos-hiring-radar.json`](../../workflows/05-hacker-news-whos-hiring-radar.json):

1. **Schedule Trigger:** Runs weekly (adjustable to monthly on the 1st for fresh HN threads).
2. **Apify Sync Call:** POSTs to `https://api.apify.com/v2/acts/potent_armadillo_rf6~hacker-news-intel-actor/run-sync-get-dataset-items?timeout=180` with:
   ```json
   {
     "mode": "whoIsHiring",
     "remoteOnly": true,
     "maxItems": 50
   }
   ```
3. **Keyword & Salary Filter (Code Node):** Matches target stack keywords (`Python`, `TypeScript`, `React`, `Go`, `Rust`, `AI`, `LLM`, `Postgres`), extracts compensation ranges (`$150k-$210k`, `USD 180,000`), and ranks salary-disclosed posts first.
4. **Output:** Sends formatted Slack blocks and archives rows to Google Sheets (`HNHiringLeads` tab).

---

## Run via Python CLI (`--dry-run` Supported)

```bash
# Preview payloads without spending credits
python3 starters/python/track_competitor_hiring.py --dry-run
python3 starters/python/hacker_news_hiring_radar.py --dry-run

# Execute live runs
export APIFY_TOKEN="your_apify_api_token"
python3 starters/python/track_competitor_hiring.py \
  --companies stripe openai linear \
  --workday-urls https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite \
  --smartrecruiters BoschGroup \
  --keywords AI Staff Engineer \
  --output hiring_radar.csv

python3 starters/python/hacker_news_hiring_radar.py \
  --keywords Python TypeScript Rust AI \
  --require-salary \
  --output hn_remote_salary_leads.csv
```

---

**Prefer weekly pre-built CSV/JSON exports or a REST API?**  
Explore live JSON/CSV samples, download the OpenAPI 3.1 spec, or subscribe to weekly B2B data feeds at the [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev).
