"""Page Object for the Waiting List app (W3).

Tests talk to the page through this class, never through raw locators, so a
change to the app's layout is fixed in one place.

Locators to use (W2): page.get_by_role("tab", name="Trend"),
page.get_by_test_id("longest-waits-table"), and so on.
"""
from playwright.sync_api import Page


class AppPage:
    def __init__(self, page: Page):
        self.page = page
        # W3: keep the locators here, e.g.
        # self.title = page.get_by_test_id("page-title")

    def open(self):
        """Go to the app's home page (base_url + "/")."""
        self.page.goto("/")
        return self

    def open_tab(self, name):
        """W3: click the tab with this label, e.g. "Trend"."""
        raise NotImplementedError("W3")

    def longest_waits_rows(self):
        """W3/W4: return what the Longest waits table shows, as a list of
        (speciality, waiting_18_plus) pairs, so W4 can compare it with S3."""
        raise NotImplementedError("W3")
