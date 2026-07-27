import re

import pytest
from playwright.sync_api import Page, expect

from tests_py.pages.add_purchase_page import AddPurchasePage
from tests_py.pages.base_page import BasePage


@pytest.mark.ui
@pytest.mark.smoke
def test_navigate_using_header_menu(page: Page, app_config) -> None:
    base = BasePage(page, app_config.base_url)
    base.goto("/")
    base.expect_nav_links(["Home", "Add Purchase", "Monthly Overview", "View Recent"])


@pytest.mark.ui
@pytest.mark.smoke
def test_add_purchase_required_fields_no_receipt(page: Page, app_config) -> None:
    add = AddPurchasePage(page, app_config.base_url)
    add.open()

    add.fill_required_fields(
        date="2026-07-01",
        business="Test Store",
        amount="12.34",
        category="Groceries",
        description="apples",
    )
    add.submit_form()
    add.expect_success_message()


@pytest.mark.ui
def test_add_purchase_with_custom_category_other(page: Page, app_config) -> None:
    add = AddPurchasePage(page, app_config.base_url)
    add.open()

    add.select_category("Other")
    add.expect_custom_category_visible()

    add.fill_required_fields(
        date="2026-07-02",
        business="Custom Shop",
        amount="5.00",
        category="Other",
        description="model kit",
    )
    add.fill_custom_category("Hobby")

    add.submit_form()
    add.expect_success_message()


@pytest.mark.ui
def test_recent_page_table_is_rendered(page: Page, app_config) -> None:
    base = BasePage(page, app_config.base_url)
    base.goto("/recent")

    expect(page.get_by_role("heading", name=re.compile("Recent Purchases", re.I))).to_be_visible()
    expect(page.locator("#purchasesTable")).to_be_visible()
