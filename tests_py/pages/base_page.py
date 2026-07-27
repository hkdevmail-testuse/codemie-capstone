from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")

    def goto(self, path: str) -> None:
        if not path.startswith("/"):
            path = "/" + path
        self.page.goto(f"{self.base_url}{path}")

    def expect_nav_links(self, links: list[str]) -> None:
        nav = self.page.locator("header nav")
        for link_text in links:
            expect(nav.get_by_role("link", name=link_text)).to_be_visible()
