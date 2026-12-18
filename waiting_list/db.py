"""Database helpers, shared by the Dash app and the tests.

Everything that touches SQLite goes through here, so the app and the tests
are guaranteed to run the *same* SQL. That's what makes the W4
data-to-screen test meaningful.

Step: T1 (Layer 2). Colin writes these. Hints are in the docstrings.
"""
from pathlib import Path

# Project root = the folder that holds this package's parent
ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "waiting.db"   # ignored by git, built by S1
SQL_DIR = ROOT / "sql"


def connect(db_path=DB_PATH):
    """Open a connection to the SQLite database and return it.

    Hints:
    - The standard library has a sqlite3 module.
    - Setting row_factory to sqlite3.Row lets you read columns by name.
    - What should happen if the database file doesn't exist yet?
    """
    raise NotImplementedError("T1: write connect()")


def run_sql(conn, name, params=()):
    """Run a saved query from the sql/ folder and return all its rows.

    Example: run_sql(conn, "s3_long_waits_by_specialty")
             reads sql/s3_long_waits_by_specialty.sql and runs it.

    Hints:
    - Build the path from SQL_DIR and name (add ".sql").
    - Path.read_text() gives you the file as a string.
    - params lets the app pass in a value, e.g. a chosen month (? placeholders).
    """
    raise NotImplementedError("T1: write run_sql()")
