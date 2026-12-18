-- S2 · Which specialty/month/group combinations appear more than once?
-- Answers: the duplicate Adult rows found on 11 Nov (e.g. Breast Surgery, Jan: 994 and 4,511).
-- Used by: T3 (tests/test_data_quality.py), and the README's headline finding
--
-- Hints: GROUP BY the columns that *should* be unique together, then HAVING COUNT(*) > 1.
-- Once you know which rows repeat, look at them side by side: which months? why?
-- Write what you find in NOTES.md before summing anything.

-- your query here
