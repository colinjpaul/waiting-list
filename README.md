# The Waiting List

How long are people waiting for outpatient appointments in Irish public hospitals? A portfolio project on the NTPF's open waiting-list data, built with **SQL, Python and Dash**, and tested like production software with **pytest, Playwright and GitHub Actions**.

## Questions

- Which specialties have the most people waiting 18 months or more?
- Is the outpatient list going up or down over the year?
- How do the Cork hospitals compare?
- Optional: waits per 1,000 people, using CSO population figures.

## Findings so far

- Some specialities have two Adult rows in the same month (e.g. Breast Surgery, Cardiology). Summing the rows as they are overstates the waits, so these are investigated before any totals. Details in `NOTES.md`.

## How it fits together

```
NTPF CSV ──► scripts/build_db.py ──► data/waiting.db (SQLite)
                                          │
                              sql/*.sql (one file per question)
                                          │
                          waiting_list/db.py  run_sql()
                             │                         │
                       app.py (Dash)          tests/ (pytest)
                             │                         │
               tests/e2e (Playwright) ◄──── same SQL, so the
               checks the screen            screen can be checked
                                            against the numbers
                             │
              .github/workflows/tests.yml runs it all on every push
```

## Tools

SQLite (DB Browser for SQLite) · Python · Dash · pytest · Playwright · GitHub Actions · optional: Power BI Desktop

## Repo layout

| Folder / file | What's in it |
| --- | --- |
| `sql/` | Saved queries, one per question, each with a comment saying what it answers |
| `scripts/build_db.py` | Loads a CSV into `data/waiting.db` |
| `waiting_list/db.py` | `connect()` and `run_sql()`, shared by the app and the tests |
| `app.py` | The Dash app, one tab per question |
| `tests/` | Data quality tests (`pytest -m data`) and browser tests in `tests/e2e/` (`pytest -m e2e`) |
| `.github/workflows/` | CI: runs the tests on every push |
| `powerbi/` | Optional Power BI report on the same results |
| `NOTES.md` | Findings and cleaning decisions |
| `LEARNING.md` | The learning plan behind the project |
| `archive/` | Earlier Python work, kept for reference |

## Running it

```
pip install -r requirements.txt
python scripts/build_db.py data/raw/OpenData_OPNational02_2026.csv data/waiting.db
python app.py           # http://127.0.0.1:8050
pytest -m data          # data quality tests
pytest -m e2e           # browser tests (app running)
```

## Data

Download the outpatient files from the [NTPF Open Data page](https://www.ntpf.ie/waiting-list-data/open-data/) into `data/raw/` (not tracked in git). Each file holds monthly snapshots of how many people are waiting, by time band. Small numbers are adjusted for privacy, so subtotals may not reconcile exactly.
