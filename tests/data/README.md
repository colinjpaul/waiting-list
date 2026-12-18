# Test data

`op_specialty_sample.csv` is 25 rows copied unchanged from
`OpenData_OPNational02_2026.csv` (NTPF outpatient by specialty, 2026):
two months (29 Jan and 26 Feb 2026) and six specialties (Breast Surgery,
Cardiology, Dermatology, Ophthalmology, Orthopaedics, Paediatrics), adult
and child rows.

It keeps the raw file's quirks on purpose, so the loader is tested on them:
commas inside numbers ("4,511"), day-first dates, a header row.

Known facts for expected values (work any others out by hand and add them here):

| Fact | Value |
|---|---|
| Data rows | 25 |
| Months | 2 |
| Specialties | 6 |
