import pytest
from playwright.sync_api import Page, expect

from tests.playwright.pages.base_page import BasePage


@pytest.mark.data
@pytest.mark.recent
def test_recent_purchases_table_shows_rows_after_seed(page: Page, base_url: str, seed_purchase):
    seed_purchase(
        date="2026-08-03",
        business="Seed Cafe",
        amount="12.34",
        category="Restaurants",
        description="seed for recent table",
    )

    ui = BasePage(page, base_url)
    ui.goto("/recent")
    ui.expect_heading("Recent Purchases")

    # Expect a table with at least one row in tbody
    table = page.locator("#purchasesTable")
    expect(table).to_be_visible()
    rows = table.locator("tbody tr")
    expect(rows).to_have_count(lambda c: c >= 1)
