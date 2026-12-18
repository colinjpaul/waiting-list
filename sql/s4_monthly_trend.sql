-- S4 · Is the outpatient list going up or down over the year?
-- Used by: the "Trend" tab (U3)
--
-- Hints: total per month first (GROUP BY archive_date).
-- Then wrap it in a CTE and use LAG(total) OVER (ORDER BY archive_date)
-- to get last month's total beside this month's, and the change between them.
-- Return: archive_date, total, change_from_last_month.

-- your query here
