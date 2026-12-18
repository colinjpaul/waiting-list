# The Waiting List

Colin's portfolio project on Irish public hospital waiting-list data (NTPF open data). Since 18 Dec 2026 it is both his **SQL project** and his **QA test lab**: NTPF CSVs → SQLite → saved SQL queries (`sql/`) → a Dash app → tests (pytest data-quality tests and Playwright) → GitHub Actions CI. Power BI is an optional extra on the same SQL results. The old Python work (PS0, P1) stays in `archive/`.

## Learning plan

Read **LEARNING.md** at the start of a session and follow its "How to help" section. Step IDs (S1–S6, T1–T4, U1–U4, W1–W5, C1–C2, A1–A3) match the Learning plan on Colin's Daily Board.

How to help, in short:
- At Colin's own pace, no deadlines. Keep sessions short and encouraging.
- **Hints, not answers.** Colin writes his own SQL, tests and code; give hints and questions, then review like an interviewer.
- Keep explanations plain and concrete.
- Encourage a line in `NOTES.md` for each finding or cleaning decision.
- If Colin has a QA interview coming up, follow his lead and work on the layer that job spec needs.

## Where things live

- **VS Code (here):** writing `.sql` files, tests, the Dash app, `README.md` and `NOTES.md`, and committing to GitHub. DB Browser for SQLite is handy for trying queries; Power BI Desktop (Windows laptop) is optional.
- **The repo: the single record of progress.** Plan in `LEARNING.md`, findings in `NOTES.md`, queries in `sql/`, tests in `tests/`, the app in `app.py`, optional Power BI files in `powerbi/`. Raw CSVs stay out of git (`data/raw/`). Old Python work in `archive/`.
- **The "Career" project in the Claude app:** planning, the job search and bigger decisions. Decisions there that change the plan land here as handoff notes below.

## Handoff notes (from Colin's planning chat in the Claude desktop app)

Colin also plans with Claude in the desktop app. That chat can't talk to this one, so notes land here. **Newest note wins.** Notes before 4 Dec 2026 are history from the old Python plan; paths like `practice/` and `notebooks/` are now under `archive/`.

- **2026-10-28 · PS0 started**
  - Repo set up: `data/raw/`, `notebooks/01_explore.ipynb`, `NOTES.md`, `requirements.txt`, `.venv` kernel.
  - Loaded `data/raw/OpenData_OPNational02_2026.csv` (outpatient by specialty, Jan–Sep 2026; NTPF publishes each month the following month).
  - All columns first loaded as text because the counts contain commas. Fixed with `pd.read_csv(..., thousands=",")`; counts are now `int64`. No missing values found so far (worth rechecking now types are numeric).
  - Covered so far: `head()`, `info()`, dtypes, `repr`, `unique()` / `nunique()` / `value_counts()`, why `np.int64(...)` appears.
  - Colin is keeping Data Wrangler for checking his work only, not for generating code.
  - **Next (PS0 continued):**
    1. Convert `ArchiveDate` with `pd.to_datetime(..., dayfirst=True)` and confirm 9 monthly snapshots.
    2. Which specialty waits longest? (e.g. most people in the 18+ months band in the latest month.)
    3. Cork hospitals needs the **by hospital** file, which isn't downloaded yet: `OpenData_OPNational01_2026.csv` from https://www.ntpf.ie/waiting-list-data/open-data/ (load it with `thousands=","` too).
    4. Is the list up or down over the year? (Total per month.)
- **2026-10-29 · housekeeping done**
  - `data/raw/` and `.DS_Store` are now in `.gitignore`; the raw CSV is no longer tracked. The README says where to download the data. Raw files live only on Colin's Mac.
- **2026-10-29 · new plan (decided in Claude Code)**
  - LEARNING.md rewritten as one plan following Stage 2 of `qualcomm_prep_plan.xlsx`: 8 weeks of a daily no-AI Python problem plus project steps towards the app. Old step IDs (S1, KP1, PS1…) are replaced; SQL and Power BI move to "Later".
  - PS0 progress: `ArchiveDate` converted; latest month filtered with a boolean mask. Sep 2026 has 74 rows but 55 specialties, because rows are split by `Adult_Child` (41 Adult, 33 Child). The column is spelled `Speciality`.
  - **Next:** find Problem 1 from the prep plan (test-log parser, 15 Oct) for review; finish PS0 (longest wait: combine adult + child or keep separate?).
- **2026-10-29 · Problem 1 moved**
  - The test-log parser is now in `practice/p01_log_parser.py` with `practice/test_p01_log_parser.py` (3 real tests plus an empty edge-case stub) and `practice/cheatsheet.py`. The old `~/code/interview_practice` folder is gone.
  - Still to do, by Colin without AI: `failing_tests` (sorted, no duplicates), `total_time` (1 dp) and the edge-case test. Then review it like an interviewer. Points already raised: docstring promises more than the code does; magic numbers (`6`, `parts[4]`); a well-formed `SKIPPED` line is counted nowhere; `LINES[4]` is unused; whole-dict asserts will break when keys are added.
  - Colin starts the new approach afresh on Fri 30 Oct 2026, beginning with finishing Problem 1.
- **2026-11-02 · routine reset until end of 2026 (decided in the Claude desktop planning chat; this note wins over anything above that conflicts)**
  - **No pressure, no deadlines.** Learning is for enjoyment until January. Don't frame the morning problem as "the daily problem" or something Colin has to do.
  - **9:30–10:30 is optional:** a Python puzzle with a QA or data flavour (parse a log, check a CSV, write a small test), Power BI on the Windows laptop, or Colin may tidy his space instead. Still no AI for writing his solution; review it like an interviewer if he does one.
  - **10:30–1:00 Mon/Wed is PS5 time** (free time on other days). PT twice a week at 11:30, days vary with the bookings (see the Golf calendar). Other weekdays are free time. Don't plan learning into these slots.
  - **2:30–3:30 is optional "project or job search time":** a small waiting-list step, an application if something good has turned up, or family time.
  - **Job search is reactive until January:** Monday job check plus at least one job action a week. Qualcomm rejected him on 30 Oct (gaps from that interview are in LEARNING.md / the board plan). NetApp via Danny is the main live lead.
  - **PL-300 / Power BI:** may start after the Intreo meeting on Tue 3 Nov. His old Windows laptop now works, so Power BI Desktop runs there. If he goes ahead, it can use either the 9:30 or the 2:30 slot and the waiting-list data (load one CSV in Power BI first). SQL and Power BI are no longer only "Later" if he chooses this.
  - **Pace:** Christmas prep and family take priority this year. Keep sessions short and encouraging; if Colin seems stretched, suggest stopping rather than pushing on.
  - **One place for planning:** Colin plans in the Claude desktop app (mornings and the Friday review) and codes here. If he starts re-planning mid-session, note it in NOTES.md and steer back to the code.
- **2026-11-13 · SQL first, own pace (decided in the Claude desktop planning chat; this note wins over anything above that conflicts)**
  - **LEARNING.md was rewritten today.** Follow it: finish P1 (log parser), then the SQL steps S1–S6 on the waiting-list data, then Power BI (B1–B2), with the Python track alongside PCAP from 7 Dec. SQL is no longer "Later".
  - **No fixed time slots.** The 9:30 and 2:30 blocks above are retired; Colin works at his own pace. The eCollege Power BI course is the main focus until 4 Dec; the waiting list is the side project.
  - **Hints only on code.** Colin writes his own code and queries; give hints and questions, then review like an interviewer.
  - **Next SQL step after P1:** S1 (load the specialty CSV into SQLite), then S2 (investigate the duplicate Adult rows found on 11 Nov before summing anything).
- **2026-11-13 (afternoon) · P1 nearly done — pick up Monday in VS Code**
  - Done: rounding once after the loop; `empty_lines` added (blank or whitespace-only lines counted separately from garbage); expected values fixed (4.6, 8.3); all 4 tests pass.
  - Print removed and docstring updated (13 Nov, 15:23). Left for "done": decide how a valid `SKIPPED` line should count (currently goes into `skipped_lines` with garbage, and its time is added) and add one test that proves it. `test_my_edge_case` currently duplicates test 3 (`LINES[0:6]` is the whole list).
  - Interview talking points (optional): `"1.2"[:-1]` silently gives `1.` if the `s` is missing; magic numbers 6/4/3/5; comments that repeat the code; shared `LINES` slices are fragile and whole-dict asserts break when a key is added.
- **2026-11-18 · Log parser dropped**
  - Colin has dropped P1 (log parser). Don't bring it up or suggest finishing it; the code stays in `practice/` as is. The next waiting-list step is S1 (load the specialty CSV into SQLite), when he picks the project up again. The Power BI course is the main focus until 4 Dec.
- **2026-11-30 · Python paused until the new year (this note wins over anything above that conflicts)**
  - December is a low-pressure month after a tough year: finish the Power BI course (ends 8 Dec), then a slow, no-pressure start on Cisco Data Analytics Essentials. PCAP is dropped (see 30 Nov note below).
  - **Don't suggest Python work before January 2027**, including S1 (the Python loading script). If Colin opens the waiting list in December, keep it Python-free: the Excel PivotTable look at the duplicate Adult rows, or loading the CSV into Power BI.
- **2026-11-30 (later) · PCAP dropped (this note wins over anything above that conflicts)**
  - Colin has dropped PCAP altogether. Don't suggest it or re-enrolling. From January 2027 he continues learning at his own pace: the waiting list, with some related Python.
- **2026-12-04 · Microsoft path, Python dropped (this note wins over anything above that conflicts)**
  - Colin is letting programming go and focusing on Microsoft tools: Excel, Power BI (Power Query, DAX, report design) and basic SQL. Don't suggest Python, pandas, pytest, the app or CI. LEARNING.md is updated.
  - The waiting list is done in Excel, Power BI and SQL (DB Browser for SQLite). PL-300 is an optional 2027 step.
  - eCollege Power BI access now runs to 15 Dec.
- **2026-12-04 (later) · repo tidied**
  - `practice/`, `notebooks/` and `requirements.txt` moved to `archive/`. This file's header and the README rewritten for the Microsoft path. Power BI files go in `powerbi/`, queries in `sql/`.
- **2026-12-08 · learning off after Power BI**
  - Colin finishes the Power BI course this week, then switches off learning until January. Cisco Data Analytics Essentials moves to January 2027. Don't suggest learning or waiting-list steps before then.
- **2026-12-09 · gentle Cisco start before Christmas**
  - Power BI by 15 Dec, then a gentle start on Cisco Data Analytics Essentials 16–18 Dec. Christmas break from 18 Dec; learning properly from January. Still no waiting-list steps before January.
- **2026-12-09 (later) · Power BI access extended to 19 Dec**
  - Aim to finish by Fri 18 Dec. The Cisco start 16–18 Dec is optional; it properly starts in January.
- **2026-12-18 · SQL + QA test lab (decided in the Claude planning chat; this note wins over anything above that conflicts)**
  - Back in Bounds is archived (it repeated what Arccos already does). The waiting list replaces it as Colin's Python / pytest / Playwright learning project, alongside SQL.
  - Python, pytest, a Dash app, Playwright and CI are back in scope **for this project** (this replaces the 4 Dec "no Python" note). LEARNING.md was rewritten today with five layers: SQL (S1–S6), data-quality tests (T1–T4), Dash (U1–U4), Playwright (W1–W5), CI and README (C1–C2).
  - QA job strategy is unchanged: keep applying and prepare for each role from its job spec. When a role comes up, jump to the layer it needs that week.
  - Christmas break until 3 Jan 2027: don't suggest steps before then. First step in January: S1.
- **2026-12-18 (later) · Layer 6: agents, and a skeleton for every layer**
  - The repo now has a shell for every layer (sql/, scripts/build_db.py, waiting_list/db.py, app.py, tests/, tests/e2e/, agents/). Stubs raise NotImplementedError or are skipped; `pytest` lists the open steps.
  - Layer 6 (A1–A3) is about learning how agents work in a real team. Rules are in `AGENT_LOG.md`.
  - **When Colin gives you a ticket-style agent task (A1)** — a goal, a "done when" command and what not to touch — do the work yourself on the branch he names, run the "done when" command, and summarise what you changed so he can log it. This is the one exception to "hints, not answers".
  - **Never do an S, T, U or W step, or A2's agent code, as an agent task.** If a ticket would complete one of those, stop and say so.
