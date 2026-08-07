from playwright.sync_api import Page, expect

from .base_page import BasePage


class AddPurchasePage(BasePage):
    PATH = "/add"

    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)

    @property
    def form(self):
        return self.page.locator("#purchaseForm")

    def fill_purchase(
        self,
        *,
        date: str,
        business: str,
        amount: str,
        category: str,
        description: str = "",
        custom_category: str | None = None,
    ) -> None:
        self.page.locator("#date").fill(date)
        self.page.locator("#business").fill(business)
        self.page.locator("#amount").fill(amount)

        # category select
        self.page.locator("#category").select_option(label=category)

        if category == "Other":
            expect(self.page.locator("#customCategory")).to_be_visible()
            if custom_category:
                self.page.locator("#customCategory").fill(custom_category)

        self.page.locator("#description").fill(description)

    def attach_receipt(self, file_path: str) -> None:
        self.page.locator("#photo").set_input_files(file_path)

    def submit(self) -> None:
        self.page.get_by_role("button", name="Add Purchase").click()

    def expect_success(self) -> None:
        expect(self.page.locator("#statusMessage")).to_contain_text(
            "Purchase added successfully!"
        )

    def expect_error(self) -> None:
        # UI is generic for failures
        expect(self.page.locator("#statusMessage")).to_contain_text("Error")
