from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url.rstrip("/")

    def goto(self, path: str) -> None:
        url = f"{self.base_url}{path}"
        self.page.goto(url)

    def nav_click(self, link_text: str) -> None:
        # Navigation is rendered as links with visible text
        self.page.get_by_role("link", name=link_text, exact=True).click()

    def expect_heading(self, heading_text: str) -> None:
        expect(self.page.get_by_role("heading", name=heading_text)).to_be_visible()
