from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.timeout = 3000  # 3 seconds instead of 5

    def navigate_to(self, url: str):
        self.page.goto(url, timeout=self.timeout)

    def click(self, locator: str):
        self.page.locator(locator).click(timeout=self.timeout)

    def fill(self, locator: str, text: str):
        self.page.locator(locator).fill(text, timeout=self.timeout)

    def wait_for_url(self, pattern: str):
        self.page.wait_for_url(pattern, timeout=self.timeout)

    def locate(self, locator: str):
        return self.page.locator(locator)