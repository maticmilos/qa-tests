import os
from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        # Use longer timeout in CI/CD environments (60s for Render's slower response)
        # Default to 10s for local development
        is_headless = os.getenv("HEADLESS", "false").lower() == "true"
        self.timeout = 10000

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