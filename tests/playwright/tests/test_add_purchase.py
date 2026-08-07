import pytest
from playwright.sync_api import Page

from tests.playwright.pages.add_purchase_page import AddPurchasePage


@pytest.mark.smoke
@pytest.mark.purchase
def test_add_purchase_success_required_fields(page: Page, base_url: str):
    add_page = AddPurchasePage(page, base_url)
    add_page.goto("/add")

    # NOTE: Template currently appears not to include real HTML form controls.
    # This test will work once templates contain elements with ids used by script.js.
    add_page.fill_purchase(
        date="2026-08-01",
        business="Coffee Shop",
        amount="4.50",
        category="Restaurants",
        description="",
    )
    add_page.submit()
    add_page.expect_success()


@pytest.mark.validation
@pytest.mark.negative
def test_add_purchase_missing_required_fields_shows_error(page: Page, base_url: str):
    add_page = AddPurchasePage(page, base_url)
    add_page.goto("/add")

    add_page.fill_purchase(
        date="2026-08-01",
        business="",
        amount="10",
        category="Groceries",
        description="Missing business",
    )
    add_page.submit()
    add_page.expect_error()


@pytest.mark.purchase
@pytest.mark.category
def test_add_purchase_other_category_custom(page: Page, base_url: str):
    add_page = AddPurchasePage(page, base_url)
    add_page.goto("/add")

    add_page.fill_purchase(
        date="2026-08-02",
        business="Pet Store",
        amount="32.10",
        category="Other",
        description="Cat food",
        custom_category="Pet Supplies",
    )
    add_page.submit()
    add_page.expect_success()
