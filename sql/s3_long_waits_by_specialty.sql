-- S3 · Which specialties have the most people waiting 18+ months, in the latest month?
-- Used by: the "Longest waits" tab (U2) and the W4 data-to-screen test
--
-- Decide first: combine adult + child per specialty, or keep them separate?
-- Hints: the latest month is MAX(archive_date); a subquery can find it.
-- Return two columns the app can show: speciality, waiting_18_plus. Biggest first.
-- Watch out: does S2's finding change your totals?

-- your query here
