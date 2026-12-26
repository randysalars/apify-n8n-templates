# Retired workflows and starters

Everything in this folder is **retired** and kept for reference only. Nothing here runs any more.

On December 26, 2026 the Apify Actors these files call began to be unpublished. A workflow or script that calls an unpublished Actor fails, so these files were moved out of `workflows/` and `starters/python/`. They are not counted in the README, not checked for affiliate links, and not part of the reliability audit.

| Retired file | Actor it called (being unpublished) |
| --- | --- |
| `workflows/05-hacker-news-whos-hiring-radar.json` and `starters/python/hacker_news_hiring_radar.py` | `hacker-news-intel-actor` |
| `workflows/08-steam-deals-player-count-tracker.json` and `starters/python/steam_deals_tracker.py` | `steam-games-intel-actor` |
| `workflows/09-sec-form-d-funded-startups-crm-n8n.json` and `starters/python/sec_form_d_funding_radar.py` | `sec-form-d-intel-actor` |
| `workflows/10-github-rising-repos-maintainer-leads-n8n.json` and `starters/python/github_rising_repos_leads.py` | `github-repo-intel-actor` |
| `workflows/13-npm-pypi-package-adoption-leads.json` and `starters/python/package_adoption_leads.py` | `package-registry-intel-actor` |

Five more Actors were unpublished at the same time. No workflow or starter in this repository used them: `sec-8k-filings-intel-actor`, `clinicaltrials-intel-actor`, `federal-register-intel-actor`, `openfda-recalls-intel-actor` and `wp-plugins-intel-actor`.

How the files are marked:

- Each workflow's name starts with `[RETIRED]`, and its first sticky note starts with a retirement notice.
- Each Python script says it is retired at the top. Run without `--dry-run`, it prints a notice and stops. `--dry-run` still prints the request the script used to send.

There is no replacement for these Actors. The workflows that still work are listed in the [main README](../README.md).
