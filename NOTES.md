## 28 Oct 2026: first look (PS0)
- File: OpenData_OPNational02_2026.csv (OP by specialty), Jan–Sep 2026
- All columns loaded as text. Cause: numbers have commas (e.g. 1,234).
  Fix: read_csv(..., thousands=","). Counts now int64.
- No missing values found (recheck after converting types).
- ArchiveDate needs pd.to_datetime(dayfirst=True).
- Confused by: unique() vs nunique(), np.int64 in repr output.

## 29 Oct 2026: working with dataframes (PS0)
- Latest month (Sep 2026): 74 rows = 55 specialties, split by Adult_Child (41 Adult, 33 Child). One row per specialty per adult/child group.
- Approach 1: add up adult and child per speciality using groupby
- Approach 2:  filter by one group using true/false (as before with latest)

## 30 Oct 2026: log parser (P1)
- A trailing comma after {...} turned my dict into a tuple - "tuple indices must be integers".
- Stopped before failing_tests / total_time.

## 11 Nov 2026:  back to waiting list data
- Set up on the Windows laptop (data re-downloaded, .venv kernel). Found duplicate Adult rows per specialty per month (e.g. Breast Surgery 994 and 4,511 in Jan): find out why before summing.”

## 4 Dec 2026: change of approach. 
- Dropped Python. Doing the waiting list in Excel, Power BI and SQL (DB Browser). Next: S1, load the specialty CSV into SQLite.

## 18 Dec 2026: new plan + S1 by hand
- Change of approach: waiting list is now my SQL + Python project and QA test lab
  (SQL → pytest → Dash → Playwright → CI, plus agents). Skeleton in place, CI green.
- First Playwright test passing locally (page title).
- S1 by hand: imported the CSV into DB Browser as op_specialty_raw.
  Row count matches the CSV (709). Query saved in sql/s1_row_count.sql.
- Problems spotted in Browse Data:
  - Column names have spaces and symbols. Rename them for easier reference (e.g. m0_6).
  - Total sorts as text, not as numbers, because of the commas. The Python script has to strip them and store numbers.
  - Dates are day-first text, so they won't sort correctly. Store them as yyyy-mm-dd.
