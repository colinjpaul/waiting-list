"""S1 (Layer 1): load a waiting-list CSV into SQLite.

You can do S1 by hand in DB Browser for SQLite first (File > Import > Table
from CSV). This script is the repeatable version, so the tests and CI can
build the same database from tests/data/op_specialty_sample.csv.

Run it (from the repo folder):
    python scripts/build_db.py data/raw/OpenData_OPNational02_2026.csv data/waiting.db

Things the raw file does that you'll need to handle (from NOTES.md, PS0):
- numbers have commas in them, e.g. "4,511"
- ArchiveDate is day-first text, e.g. 29/01/2026 (SQLite likes 2026-01-29)
- the file starts with a BOM (open it with encoding="utf-8-sig")

Step: S1. Colin writes this.
"""
import sys


def build(csv_path, db_path):
    """Create the table and load every row of csv_path into db_path.

    Suggested shape:
    1. Open the database (sqlite3.connect) and CREATE TABLE IF NOT EXISTS
       op_specialty (archive_date, adult_child, speciality,
                     m0_6, m6_12, m12_18, m18_plus, total)
       Pick a type for each column. Which ones are INTEGER?
    2. DELETE FROM the table first, so running the script twice is safe.
    3. Read the CSV with csv.DictReader, clean each row, INSERT it.
    4. Commit, then print how many rows went in. Does it match the CSV?
    """
    raise NotImplementedError("S1: write build()")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: python scripts/build_db.py <csv_path> <db_path>")
    build(sys.argv[1], sys.argv[2])
