from playwright.sync_api import Page, expect

from .base_page import BasePage


class AddPurchasePage(BasePage):
    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

        self.date = page.locator("#date")
        self.business = page.locator("#business")
        self.amount = page.locator("#amount")
        self.category = page.locator("#category")
        self.custom_category = page.locator("#customCategory")
        self.description = page.locator("#description")
        self.photo = page.locator("#photo")
        self.submit = page.get_by_role("button", name="Add Purchase")
        self.status = page.locator("#statusMessage")

    def open(self) -> None:
        self.goto("/add")

    def select_category(self, name: str) -> None:
        self.category.select_option(label=name)

    def fill_required_fields(
        self,
        *,
        date: str,
        business: str,
        amount: str,
        category: str,
        description: str | None = None,
    ) -> None:
        self.date.fill(date)
        self.business.fill(business)
        self.amount.fill(amount)
        self.select_category(category)
        if description is not None:
            self.description.fill(description)

    def fill_custom_category(self, value: str) -> None:
        self.custom_category.fill(value)

    def submit_form(self) -> None:
        self.submit.click()

    def expect_success_message(self) -> None:
        expect(self.status).to_have_text("Purchase added successfully!")

    def expect_custom_category_visible(self) -> None:
        expect(self.custom_category).to_be_visible()
        expect(self.custom_category).to_have_attribute("required", "")
