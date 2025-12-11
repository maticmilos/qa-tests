from page_objects.base_page import BasePage


class TestPlanCreatePage(BasePage):
    __test__ = False  # Tell pytest this is not a test class

    # http://localhost:8000/testplans/create/
    PAGE_URL = "/testplans/create/"

    # Locators
    NAME_INPUT = '[data-test="testplan-name-input"]'
    DESCRIPTION_INPUT = '[data-test="testplan-description-input"]'
    TESTCASES_SELECT = '[data-test="testplan-testcases-select"]'
    SUBMIT_BUTTON = '[data-test="submit-button"]'
    CANCEL_BUTTON = '[data-test="cancel-button"]'

    def fill_name(self, name: str):
        """Fill the test plan name input"""
        self.fill(self.NAME_INPUT, name)

    def fill_description(self, description: str):
        """Fill the test plan description textarea"""
        self.fill(self.DESCRIPTION_INPUT, description)

    def select_testcases(self, testcase_names: list):
        """
        Select test cases by checking checkboxes in the checkbox list.

        Args:
            testcase_names: List of test case names to select
        """
        # Wait for test cases to load
        self.page.wait_for_timeout(1000)

        # Test cases are displayed as checkboxes in a div.checkbox-list
        for testcase_name in testcase_names:
            # Find all labels in the test cases container
            labels = self.page.locator(f'{self.TESTCASES_SELECT} label').all()

            # Find the label that contains the test case name and click it
            for label in labels:
                label_text = label.text_content()
                if label_text and testcase_name in label_text:
                    # Click the label itself - this will toggle the associated checkbox
                    label.click()
                    # Wait for checkbox state to update (let JavaScript process the change)
                    self.page.wait_for_timeout(200)
                    break

    def click_cancel(self):
        """Click the cancel button"""
        self.click(self.CANCEL_BUTTON)
        from page_objects.testplans_list_page import TestPlansListPage
        return TestPlansListPage(self.page)

    def create_testplan(self, name: str, description: str = "", testcase_names: list = None):
        """
        Complete helper method to create a test plan.

        Args:
            name: Test plan name (required)
            description: Test plan description (optional)
            testcase_names: List of test case names to associate (optional)
        """
        self.fill_name(name)
        if description:
            self.fill_description(description)
        if testcase_names:
            self.select_testcases(testcase_names)
        self.click(self.SUBMIT_BUTTON)
        # Wait for navigation to complete
        self.page.wait_for_url("**/testplans/", timeout=5000)
        from page_objects.testplans_list_page import TestPlansListPage
        return TestPlansListPage(self.page)
