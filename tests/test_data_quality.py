"""Layer 2: data quality tests (T2-T4).

Each test is skipped until you write it: delete the pytest.skip line, then
fill in Arrange / Act / Assert. Run with:  pytest -m data

The sample data's known facts are in tests/data/README.md. Use them as your
expected values, worked out by hand, never by the code under test.
"""
import pytest

pytestmark = pytest.mark.data


def test_row_count_matches_csv(db):
    """T2: every CSV row made it into SQLite, no more, no fewer.

    Arrange: count the data rows in SAMPLE_CSV (from conftest) yourself.
    Act:     run sql/s1_row_count.sql through run_sql().
    Assert:  the two numbers match.
    """
    pytest.skip("T2: not written yet")


def test_no_duplicate_rows(db):
    """T3: each month + adult/child group + specialty appears only once.

    Act:    run sql/s2_duplicate_rows.sql.
    Assert: it returns no rows.

    This one SHOULD fail at first on the January sample rows. That's the
    point: it's the duplicate Adult rows finding, caught by a test. Decide
    how to handle them (S2 + NOTES.md), then make it pass honestly.
    """
    pytest.skip("T3: not written yet")


@pytest.mark.parametrize("month", ["2026-01-29", "2026-02-26"])
def test_time_bands_add_up_to_total(db, month):
    """T4: for every row in a month, the four time bands add up to Total.

    The NTPF notes say small numbers are adjusted for privacy, so subtotals
    may not reconcile exactly. Decide: exact match, or a small tolerance?
    Write your reason in NOTES.md.
    """
    pytest.skip("T4: not written yet")
