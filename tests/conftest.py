"""Shared pytest fixtures (Layer 2, T1).

The data tests never touch data/waiting.db. They build a small database from
tests/data/op_specialty_sample.csv in a temporary folder, so every run starts
from known data, on your laptop and in CI alike.
"""
from pathlib import Path

import pytest

SAMPLE_CSV = Path(__file__).parent / "data" / "op_specialty_sample.csv"


@pytest.fixture(scope="session")
def sample_db(tmp_path_factory):
    """Build a SQLite database from the sample CSV and return its path.

    T1 hints:
    - tmp_path_factory.mktemp("db") gives you a fresh folder for the session.
    - Reuse scripts/build_db.py's build() so the test database is made the
      same way as the real one (import it: from scripts.build_db import build).
    - Return the path; the db fixture below opens it.
    """
    pytest.skip("T1: build the sample database (needs S1's build() first)")


@pytest.fixture
def db(sample_db):
    """An open connection to the sample database, closed after each test.

    T1 hints: use waiting_list.db.connect(sample_db), then `yield` it and
    close it after the yield.
    """
    pytest.skip("T1: open a connection to the sample database")
