# The Waiting List

How long are people waiting for outpatient appointments in Irish public hospitals? A portfolio project on the NTPF's open waiting-list data, built with **Excel, Power BI and SQL**.

## Questions

- Which specialties have the most people waiting 18 months or more?
- Is the outpatient list going up or down over the year?
- How do the Cork hospitals compare?
- Optional: waits per 1,000 people, using CSO population figures.

## Findings so far

- Some specialities have two Adult rows in the same month (e.g. Breast Surgery, Cardiology). Summing the rows as they are overstates the waits, so these are investigated before any totals. Details in `NOTES.md`.

## Tools

Excel (PivotTables, Power Query) · Power BI Desktop (Power Query, DAX, report design) · SQLite (DB Browser for SQLite)

## Repo layout

| Folder / file | What's in it |
| --- | --- |
| `powerbi/` | The Power BI report (`.pbix`) and screenshots |
| `sql/` | Saved queries, each with a comment saying what it answers |
| `NOTES.md` | Findings and cleaning decisions |
| `LEARNING.md` | The learning plan behind the project |
| `archive/` | Earlier Python work, kept for reference |

## Data

Download the outpatient files from the [NTPF Open Data page](https://www.ntpf.ie/waiting-list-data/open-data/) into `data/raw/` (not tracked in git). Each file holds monthly snapshots of how many people are waiting, by time band. Small numbers are adjusted for privacy, so subtotals may not reconcile exactly.
