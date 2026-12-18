"""Layer 4: Playwright tests (W1-W5). Run with:  pytest -m e2e

The app must be running (python app.py in a second terminal) until W1's
fixture does it for you.
"""
import pytest
from playwright.sync_api import Page, expect

pytestmark = pytest.mark.e2e


#@pytest.mark.skip(reason="W1: un-skip once the app is running (python app.py)")
def test_title_is_shown(page: Page):
    """W1: the smallest useful test: the app loads and shows its title.

    Delete the skip line above first in January to prove pytest-playwright is set up.
    Run it watching:  pytest -m e2e --headed --slowmo 500
    """
    page.goto("/")
    expect(page.get_by_test_id("page-title")).to_have_text("The Waiting List")


@pytest.mark.skip(reason="W2: not written yet")
def test_each_tab_opens(page: Page):
    """W2: click each tab and check its panel shows. Use get_by_role("tab", ...)
    and expect(...).to_be_visible(); no sleeps."""


@pytest.mark.skip(reason="W4: needs S3, U2 and W3 first")
def test_longest_waits_match_sql(page: Page):
    """W4: the headline test. What the Longest waits tab shows must equal what
    sql/s3_long_waits_by_specialty.sql returns.

    Arrange: run S3 through run_sql() to get the expected rows.
    Act:     AppPage(page).open().longest_waits_rows()
    Assert:  same specialties, same numbers, same order.
    """
