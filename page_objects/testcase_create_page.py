from page_objects.base_page import BasePage


class TestCaseCreatePage(BasePage):
    __test__ = False  # Tell pytest this is not a test class

    # http://localhost:8000/testcases/create/
    PAGE_URL = "/testcases/create/"

    # Locators
    NAME_INPUT = '[data-test="testcase-name-input"]'
    DESCRIPTION_INPUT = '[data-test="testcase-description-input"]'
    STEPS_INPUT = '[data-test="testcase-steps-input"]'
    EXPECTED_INPUT = '[data-test="testcase-expected-input"]'
    FEATURES_SELECT = '[data-test="testcase-features-select"]'
    SUBMIT_BUTTON = '[data-test="submit-button"]'
    CANCEL_BUTTON = '[data-test="cancel-button"]'

    def fill_name(self, name: str):
        """Fill the test case name input"""
        self.fill(self.NAME_INPUT, name)

    def fill_description(self, description: str):
        """Fill the test case description textarea"""
        self.fill(self.DESCRIPTION_INPUT, description)

    def fill_jira_link(self, jira_link: str):
        """Fill the test case Jira link input"""
        self.fill(self.JIRA_INPUT, jira_link)

    def select_features(self, feature_names: list):
        """
        Select features by checking checkboxes in the checkbox list.

        Args:
            feature_names: List of feature names to select
        """
        # Wait for features to load
        self.page.wait_for_timeout(1000)

        # Features are displayed as checkboxes in a div.checkbox-list
        for feature_name in feature_names:
            # Find all labels in the features container
            labels = self.page.locator(f'{self.FEATURES_SELECT} label').all()

            # Find the label that contains the feature name and click it
            for label in labels:
                label_text = label.text_content()
                if label_text and feature_name in label_text:
                    # Click the label itself - this will toggle the associated checkbox
                    label.click()
                    break

    def click_cancel(self):
        """Click the cancel button"""
        self.click(self.CANCEL_BUTTON)
        from page_objects.testcases_list_page import TestCasesListPage
        testcases_list_page = TestCasesListPage(self.page)
        return testcases_list_page

    def create_testcase(self, name: str, description: str = "", jira_link: str = "", feature_names: list = None):
        """
        Complete helper method to create a test case.

        Args:
            name: Test case name (required)
            description: Test case description (optional)
            jira_link: Jira link (optional)
            feature_names: List of feature names to associate (optional)
        """
        self.fill_name(name)
        if description:
            self.fill_description(description)
        if jira_link:
            self.fill_jira_link(jira_link)
        if feature_names:
            self.select_features(feature_names)
        self.click(self.SUBMIT_BUTTON)
        from page_objects.testcases_list_page import TestCasesListPage
        testcases_list_page = TestCasesListPage(self.page)
        return testcases_list_page
