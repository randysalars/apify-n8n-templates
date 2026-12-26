# Build a Multi-ATS Hiring Radar in n8n (Greenhouse, Lever, Ashby, Workday, SmartRecruiters)

Tracking competitor hiring across separate career sites usually breaks on Workday paging and on five different job feed formats.

This setup uses one browserless Apify Actor, one ready-to-import n8n workflow and one zero-dependency Python script:

- [Career Site Jobs Scraper: Greenhouse, Lever, Ashby & Workday](https://apify.com/potent_armadillo_rf6/career-site-jobs-scraper?fpr=wn3iw2) (`potent_armadillo_rf6~career-site-jobs-scraper`, live on Apify Store)

> **Renamed on December 26, 2026.** This Actor was called `ats-jobs-intel-actor`. The separate `workday-smartrecruiters-ats-actor` was merged into it, so one run now reads all five job systems. The Hacker News "Who's Hiring" workflow that used to be part of this tutorial is retired, because its Actor is being unpublished. See [`retired/`](../../retired/README.md).

---

## Price

- `$0.002` for each job delivered.
- `$0.00005` for each run started.
- Jobs removed by your filters and duplicates are not charged.

Example: 500 jobs cost `$1.00`.

---

## Input

| Field | What it does |
| --- | --- |
| `companies` | A company name as it appears in its job board address (`stripe`, `openai`), a Greenhouse, Lever or Ashby board URL, a Workday career site URL, or `smartrecruiters:CompanyName`. Leave empty to search the Actor's built-in company directory. |
| `keywords` | Keep jobs whose title, department or team has any of these words. |
| `locations`, `remoteOnly` | Keep jobs in these places, or only remote jobs. |
| `minSalary`, `postedWithinDays` | Keep jobs with a stated pay range that reaches this amount, or published in the last N days. |
| `maxItems`, `maxJobsPerCompany` | Caps for the whole run and for each company. `maxItems` caps what a run can cost. |
| `includeDescription` | Adds the job text. On Workday and SmartRecruiters it also fills in pay, country and job type, and runs take longer. |
| `onlyNew` | For scheduled runs: return only jobs the Actor has not delivered before. |

Each row has `company`, `companySlug`, `ats`, `jobId`, `title`, `department`, `team`, `location`, `country`, `isRemote`, `employmentType`, `salaryMin`, `salaryMax`, `salaryCurrency`, `publishedAt`, `jobUrl` and `applyUrl`.

---

## Workflow: Daily 5-Platform ATS Hiring & Salary Radar

Import [`workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json`](../../workflows/02-daily-competitor-ats-hiring-salary-radar-slack.json):

1. **Schedule Trigger:** Runs daily at `08:00`.
2. **One HTTP Request:** Calls `potent_armadillo_rf6~career-site-jobs-scraper/run-sync-get-dataset-items` with one `companies` list:
   ```json
   {
     "companies": [
       "stripe",
       "openai",
       "linear",
       "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite",
       "https://salesforce.wd12.myworkdayjobs.com/External_Career_Site",
       "smartrecruiters:BoschGroup",
       "smartrecruiters:Equinox"
     ],
     "keywords": ["AI", "Staff", "Product", "Engineer"],
     "remoteOnly": false,
     "maxJobsPerCompany": 15,
     "maxItems": 200,
     "includeDescription": true
   }
   ```
3. **Normalize:** Deduplicates by `${ats}:${company}:${jobId}`, formats pay ranges, and sorts roles with stated pay first.
4. **Dual Output:** Sends a Block Kit digest to Slack and upserts every role to the `HiringArchive` tab in Google Sheets.

---

## Run via Python CLI (`--dry-run` Supported)

```bash
# Preview the request without spending credits
python3 starters/python/track_competitor_hiring.py --dry-run

# Run live
export APIFY_TOKEN="your_apify_api_token"
python3 starters/python/track_competitor_hiring.py \
  --companies stripe openai linear \
  --workday-urls https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite \
  --smartrecruiters BoschGroup \
  --keywords AI Staff Engineer \
  --output hiring_radar.csv
```

The script sends everything to the one Actor. `--smartrecruiters BoschGroup` is sent as `smartrecruiters:BoschGroup`.

---

**Prefer weekly pre-built CSV/JSON exports or a REST API?**  
Explore live JSON/CSV samples, download the OpenAPI 3.1 spec, or subscribe to weekly B2B data feeds at the [Signal Feeds Hub](https://signal-feeds-hub.randy-232.workers.dev).
