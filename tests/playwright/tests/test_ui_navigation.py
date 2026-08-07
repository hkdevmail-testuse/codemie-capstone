import pytest
from playwright.sync_api import Page

from tests.playwright.pages.base_page import BasePage


@pytest.mark.smoke
@pytest.mark.navigation
def test_navigation_to_add_purchase(page: Page, base_url: str):
    home = BasePage(page, base_url)
    home.goto("/")
    home.nav_click("Add Purchase")
    home.expect_heading("Add a Purchase")
