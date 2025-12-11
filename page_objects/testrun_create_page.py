from page_objects.base_page import BasePage
from page_objects.testruns_list_page import TestRunsListPage


class TestRunCreatePage(BasePage):
    __test__ = False  # Tell pytest this is not a test class

    # http://localhost:8000/testruns/create/
    PAGE_URL = "/testruns/create/"

    # Locators
    TESTPLAN_SELECT = '[data-test="testrun-testplan-select"]'
    SUBMIT_BUTTON = '[data-test="submit-button"]'
    CANCEL_BUTTON = '[data-test="cancel-button"]'

    def select_testplan(self, testplan_name: str):
        """Select test plan from dropdown by finding option that starts with testplan_name"""
        # Wait for dropdown to be populated
        self.page.wait_for_timeout(1000)

        # Find the option that starts with testplan_name (ignoring the test case count suffix)
        option_selector = f"{self.TESTPLAN_SELECT} option"
        options = self.page.locator(option_selector).all()

        for option in options:
            option_text = option.text_content()
            # Match if option text starts with testplan_name (e.g., "TP Name (X test cases)")
            if option_text.startswith(testplan_name):
                option_value = option.get_attribute('value')
                self.page.select_option(self.TESTPLAN_SELECT, value=option_value)
                return

        raise Exception(f"Test plan '{testplan_name}' not found in dropdown")

    def click_cancel(self):
        """Click the cancel button"""
        self.click(self.CANCEL_BUTTON)
        testruns_list_page = TestRunsListPage(self.page)
        return testruns_list_page

    def create_testrun(self, testplan_name: str):
        """
        Complete helper method to create a test run.

        Args:
            testplan_name: Test plan name to select (required)
        """
        self.select_testplan(testplan_name)
        self.click(self.SUBMIT_BUTTON)
        testruns_list_page = TestRunsListPage(self.page)
        return testruns_list_page
