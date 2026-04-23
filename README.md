# PM Jobs – Bangalore · Referral Dashboard

A live, self-updating dashboard that tracks Product Manager job openings in Bangalore on LinkedIn, filters by experience (≤5 years), and surfaces warm referral contacts (IIT Kanpur + GoKwik alumni) for each listing.

## Features

- **Live job cards** — title, company, location, experience tag, posted date
- **Fit analysis** — per-job strengths and gaps against your resume
- **Referral strategy** — warm (IITK/GoKwik alumni) and cold contacts with suggested outreach messages
- **Fit filter tabs** — All / Good Fit / Partial / Weak Fit
- **Search** — filter by title or company
- **Auto-refresh** — dashboard polls `jobs.json` every 30 minutes
- **Email digest** — scheduled task sends a digest to `sbamoria99@gmail.com` at 8 am and 6 pm

## Files

| File | Purpose |
|------|---------|
| `index.html` | Dashboard UI (single-file, no build step) |
| `jobs.json` | Job data written by the scheduled scraper |
| `server.py` | Local HTTP server on `localhost:8765` |

## Running locally

```bash
cd pm-jobs-dashboard
python3 server.py
```

Then open [http://localhost:8765](http://localhost:8765).

## Data pipeline

```
LinkedIn (Chrome MCP)
  └─► pm-jobs-data-refresh (every 30 min)
        ├─ filters ≤5 yrs experience
        ├─ runs referral-finder analysis
        └─ writes jobs.json
              └─► index.html polls jobs.json every 30 min
                    └─► pm-jobs-bangalore-update (8 am / 6 pm)
                          └─ sends email digest via Gmail MCP
```

## Job sources

All job links point to verified LinkedIn listings (`in.linkedin.com/jobs/view/…`). The scheduled task re-scrapes LinkedIn via Claude in Chrome every 30 minutes and overwrites `jobs.json`.
