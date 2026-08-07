import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_add_page_has_expected_form_hooks(page: Page, base_url: str):
    """Contract test: templates must provide the DOM hooks used by static/script.js.

    Current repository templates appear to be placeholder/markdown-like content.
    This test will fail until templates are updated to include actual HTML elements.
    """
    page.goto(f"{base_url.rstrip('/')}/add")

    # Required DOM hooks
    expect(page.locator("#purchaseForm")).to_be_visible()
    expect(page.locator("#date")).to_be_visible()
    expect(page.locator("#business")).to_be_visible()
    expect(page.locator("#amount")).to_be_visible()
    expect(page.locator("#category")).to_be_visible()
    expect(page.locator("#customCategory")).to_be_visible()
    expect(page.locator("#description")).to_be_visible()
    expect(page.locator("#photo")).to_be_visible()
    expect(page.locator("#statusMessage")).to_be_visible()


@pytest.mark.smoke
def test_recent_page_has_purchases_table(page: Page, base_url: str):
    page.goto(f"{base_url.rstrip('/')}/recent")
    expect(page.locator("#purchasesTable")).to_be_visible()
