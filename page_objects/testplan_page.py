from page_objects.base_page import BasePage


class TestPlanPage(BasePage):
    __test__ = False  # Tell pytest this is not a test class

    # http://localhost:8000/testplans/97/
    PAGE_URL = "/testplans/{id}/"
    EDIT_BUTTON = '[data-test="edit-button"]'
    NAME_TEXT = '[data-test="testplan-name"]'
    DESCRIPTION_TEXT = '[data-test="testplan-description"]'
    TESTCASES_LIST = '[data-test="testcases-list"]'

    def edit_testplan(self):
        self.page.click(self.EDIT_BUTTON)
        from page_objects.testplan_edit_page import TestPlanEditPage
        return TestPlanEditPage(self.page)

    def has_testcase(self, testcase_name: str) -> bool:
        """
        Check if a specific test case is displayed in the test plan's test cases list.

        Args:
            testcase_name: The test case name to check for

        Returns:
            True if the test case is found, False otherwise
        """
        from playwright.sync_api import TimeoutError as PlaywrightTimeout

        # Wait for test cases list to appear
        try:
            self.page.wait_for_selector(self.TESTCASES_LIST, timeout=5000, state='visible')
            testcases_content = self.page.locator(self.TESTCASES_LIST).text_content()
            return testcase_name in testcases_content
        except PlaywrightTimeout:
            return False
