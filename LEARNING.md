# Learning Path — The Waiting List

Colin's learning plan, built into **one portfolio project** on Irish public hospital waiting list data (NTPF). Each step is a real change to this repo, so the learning and the portfolio grow together.

**Updated 2026-12-18: SQL project and QA test lab in one.** The waiting list is now where Colin practises **SQL** and **QA automation** (pytest, Playwright, CI). Back in Bounds is archived: it mostly repeated what Arccos already does. QA job strategy is unchanged: keep applying, and prepare for each role from its job spec.

**How it fits together:**

```
NTPF CSVs → SQLite → saved SQL queries (sql/) → Dash app → tests (pytest + Playwright) → CI
```

**Why:** real public-sector health data, a clear story (the duplicate Adult rows), and a full test stack on top of it. It serves both the QA job search and the longer-term data / admin direction.

**back_in_bounds** is archived and stays public as evidence of earlier test and defect work. Nothing there is deleted.

## Courses alongside the project

| When | Course | Feeds into |
|---|---|---|
| Done 16 Dec 2026 | eCollege *Introduction to Power BI* | Optional Power BI step below |
| From January 2027, own pace | Cisco *Data Analytics Essentials* (Excel, SQL; open until 25 May 2027) | Layer 1 |
| 2027, optional | PL-300 *Microsoft Power BI Data Analyst* | Decide at the end-of-March review |

## The skeleton (added 18 Dec 2026)

The repo has a shell for every layer: `sql/` question files, `scripts/build_db.py`, `waiting_list/db.py`, `app.py` with placeholder tabs, `tests/` and `tests/e2e/` with skipped test stubs, and a CI workflow. Each file says which step fills it in. Nothing is solved: `pytest` runs and lists every skipped step as the to-do list.

Where each step lives:

```
CSV ─► scripts/build_db.py (S1) ─► data/waiting.db
                                        │
                     sql/s1 … s6.sql  (one question per file)
                                        │
                  waiting_list/db.py  run_sql()  (T1)
                      │                          │
               app.py (Dash, U1–U4)      tests/test_data_quality.py (T2–T4)
                      │                          runs on a 25-row sample CSV
         tests/e2e/ Playwright (W1–W5)
         checks that the screen matches the same SQL (W4)
                      │
         .github/workflows/tests.yml (C1) runs it all on push

  agents/data_question_agent.py (A2) ─► run_sql() read-only ─► tests/test_agent_evals.py
  AGENT_LOG.md (A1) ─ every task given to an agent, and what had to be fixed
```

## How the time is used

- **At Colin's own pace. No deadlines.** One afternoon session a week is plenty.
- **Work through the layers in order**, one step per session.
- **When a QA role comes up:** read the job spec and jump to the layer it asks for that week (e.g. Playwright-heavy role → Layer 4). Then come back.
- **Progress checklist:** the Learning plan panel on Colin's *Daily Board* mirrors this file. Step IDs match.

## How to help (for Claude in VS Code)

- **Colin writes his own SQL, tests and code.** Give hints, questions and the problem statement, not solutions. Afterwards, review it like an interviewer would: correctness, edge cases, naming, tests, and how he'd explain it out loud. Suggest a better version only after he's had his go.
- Start by checking `NOTES.md`, `sql/` and `tests/` to see where he's up to.
- Keep changes small and committed per step, with a clear commit message.
- Encourage a line in `NOTES.md` for each finding or cleaning decision.
- Raw CSVs and `data/waiting.db` stay out of git (`data/` is ignored); the README says where each file came from.

---

## Layer 1 · SQL in SQLite (from January)

Load the data with DB Browser for SQLite (or a small Python load script). Save each good query as a `.sql` file in `sql/` with a comment saying what it answers. The app and the tests reuse these files.

- [ ] **S1** Load the outpatient-by-specialty CSV into SQLite (`data/waiting.db`). Check the row count matches the CSV.
- [ ] **S2** Investigate the duplicate Adult rows found on 11 Nov (e.g. Breast Surgery 994 and 4,511 in January) with `GROUP BY … HAVING COUNT(*) > 1`. Find out why before summing anything. Note the answer in `NOTES.md`.
- [ ] **S3** Which specialties have the most people waiting 18+ months in the latest month? Decide: combine adult + child, or keep separate.
- [ ] **S4** Is the list up or down over the year? Total per month, then month-on-month change with `LAG()`.
- [ ] **S5** Load the by-hospital file (`OpenData_OPNational01_2026.csv`) and answer: how many are waiting at Cork hospitals?
- [ ] **S6** `RANK()` specialties by long waits each month; a CTE that combines S3 and S4.

## Layer 2 · Data quality tests (pytest)

- [ ] **T1** `tests/conftest.py`: a fixture that opens `waiting.db` and a helper that runs a saved `.sql` file.
- [ ] **T2** Test: the row count in SQLite matches the CSV.
- [ ] **T3** Test: no duplicate specialty / month / adult-child rows. It should fail until the S2 finding is handled. That's the interview story.
- [ ] **T4** Test: the time bands add up to the total, parametrized over every month.

## Layer 3 · Dash app

- [ ] **U1** App skeleton (`app.py`) that gets its numbers from the `sql/` queries, not from separate pandas code.
- [ ] **U2** Tab: longest waits by specialty (S3). Add `data-testid` attributes to key components from the start.
- [ ] **U3** Tab: trend over the year (S4).
- [ ] **U4** Tab: Cork hospitals (S5).

## Layer 4 · Playwright (pytest-playwright)

- [ ] **W1** Setup: `pytest.ini` with `base_url`; a session fixture that starts the app and waits for it.
- [ ] **W2** Locators with `get_by_role` / `get_by_test_id`; assertions with `expect()` (no manual waits).
- [ ] **W3** Page Object Model: one page class per tab in `tests/pages/`.
- [ ] **W4** Data-to-screen test: the number shown on screen matches the result of the same SQL query.
- [ ] **W5** Tracing on failure (`--tracing retain-on-failure`) and a cross-browser run.

## Layer 5 · CI and README

- [ ] **C1** GitHub Actions workflow: install, build the database from a small sample CSV in `tests/data/`, run the data tests and Playwright, upload traces on failure.
- [ ] **C2** README: CI badge, an app screenshot, and the duplicate-rows finding as the headline.

## Layer 6 · Agents (alongside the others)

How AI agents work in a real team, and how to test them. Ground rules and the task log are in `AGENT_LOG.md`: agents get chores, never the S/T/U/W learning steps.

- [ ] **A1** Agent as a teammate (after S1–S2): write a ticket-style task for Claude Code (goal, "done when" command, what not to touch), let it work on its own branch, review the diff like a pull request, log it in `AGENT_LOG.md`. Repeat now and again.
- [ ] **A2** Build a small agent (after T1): `agents/data_question_agent.py` answers plain-English questions by choosing SQL through two tools (`list_tables`, `run_readonly_sql`, read-only). Plus `tests/test_agent_evals.py`: questions with answers worked out by hand. Needs an Anthropic API key (env variable, spend limit set).
- [ ] **A3** Optional, after C1: Claude's GitHub Action reviews each pull request.

## Optional

- [ ] **B1** A one-page Power BI report on the same SQL results (useful for admin / reporting roles). Save the `.pbix` and a screenshot in `powerbi/`.
- [ ] **C3** Decide at the end-of-March review whether to sit PL-300.

## Dropped

- PS0 (first look in `archive/notebooks/01_explore.ipynb`) and P1 (log parser) are archived. Their open questions moved to S2–S4.

---

## The data

- Source: NTPF Open Data page — https://www.ntpf.ie/waiting-list-data/open-data/
- Lists: Outpatient (OP), Inpatient/Day Case (IPDC), GI Endoscopy. Each has a "by hospital" and a "by specialty" file per year.
- Each file holds **monthly snapshots** of how many people are waiting, in time bands (0–6, 6–12, 12–18, 18+ months). It is not activity data: no numbers treated or removed.
- Privacy adjustments: cells under 5 are replaced with an average of the small values, and specialty/hospital combinations under 20 people are grouped as "Small Volume". Subtotals may not reconcile exactly.
- Format changed in April 2021 (separate adult and child reports). Older files (2014–Mar 2021) are on data.gov.ie.
- Context data: CSO population figures (data.cso.ie, PxStat) for waits per head of population.
