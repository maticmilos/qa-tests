from page_objects.base_page import BasePage


class TestRunsListPage(BasePage):
    __test__ = False  # Tell pytest this is not a test class

    """Page object for Test Runs list page"""
    # http://localhost:8000/testruns/
    PAGE_URL = "/testruns/"

    # Locators
    ADD_BUTTON = '[data-test="add-testrun-button"]'
    TESTRUN_ITEM = 'ul#testruns-list li'
    TESTRUN_NAME = '[data-test="testrun-name"]'
    TESTRUN_STATUS = '[data-test="testrun-status"]'
    FORM_TESTPLAN = '[data-test="testrun-form-testplan-select"]'
    TESTRUN_CASE_ROW = '[data-test="test-run-case-row"]'
    TESTRUN_CASE_STATUS = '[data-test="test-run-case-status"]'

    def click_add_testrun(self):
        """Click the add test run button to show create form"""
        self.click(self.ADD_BUTTON)

    def click_create_testrun(self):
        """Navigate to test run create page"""
        self.page.locator(self.ADD_BUTTON).click()
        from page_objects.testrun_create_page import TestRunCreatePage
        return TestRunCreatePage(self.page)

    def testrun_exists_by_partial_name(self, partial_name: str) -> bool:
        """Check if test run exists in the list by partial name match"""
        from playwright.sync_api import TimeoutError as PlaywrightTimeout

        # Wait for at least one test run to appear in the list
        try:
            self.page.wait_for_selector(self.TESTRUN_NAME, timeout=5000, state='visible')
        except PlaywrightTimeout:
            # If no test runs exist in the list, return False
            return False

        # Now get all test run names
        testrun_names = self.page.locator(self.TESTRUN_NAME).all_text_contents()
        return any(partial_name in name for name in testrun_names)

    def click_first_testrun(self):
        """Click on the first test run in the list to open edit modal"""
        # Wait for JavaScript to load
        first_item = self.page.locator(self.TESTRUN_ITEM).first
        first_item.click()


    def get_testrun_count(self) -> int:
        """Get the number of test runs in the list"""
        self.page.locator(self.TESTRUN_ITEM).wait_for(state='visible', timeout=5000)
        return self.page.locator(self.TESTRUN_ITEM).count()