-- S1 · Did every row make it in?
-- Answers: how many rows are in op_specialty? Compare with the CSV (wc -l, minus the header).
-- Used by: T2 (tests/test_data_quality.py)
--
-- Table: op_specialty(archive_date, adult_child, speciality,
--                     m0_6, m6_12, m12_18, m18_plus, total)

SELECT COUNT(*) FROM op_specialty_raw;
