-- S6 · Rank specialties by long waits, every month
-- Answers: which specialties stay at the top all year, and which ones climb?
--
-- Hints: a CTE that builds S3's numbers for every month (not just the latest),
-- then RANK() OVER (PARTITION BY archive_date ORDER BY waiting_18_plus DESC).

-- your query here
