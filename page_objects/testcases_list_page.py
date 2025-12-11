from page_objects.base_page import BasePage


class TestCasesListPage(BasePage):
    __test__ = False  # Tell pytest this is not a test class

    """Page object for Test Cases list page"""
    # http://localhost:8000/testcases/
    PAGE_URL = "/testcases/"

    # Locators
    ADD_BUTTON = '[data-test="add-testcase-button"]'
    TESTCASE_ITEM = 'ul#testcases-list li'
    TESTCASE_NAME = '[data-test="testcase-name"]'
    TESTCASE_FEATURES = '[data-test="testcase-features"]'


    def click_create_testcase(self):
        """Create a new test case"""
        self.page.locator(self.ADD_BUTTON).click()
        from page_objects.testcase_create_page import TestCaseCreatePage
        return TestCaseCreatePage(self.page)

    def testcase_exists_by_name(self, testcase_name: str) -> bool:
        """Check if test case exists in the list by name"""
        from playwright.sync_api import TimeoutError as PlaywrightTimeout

        # Wait for at least one test case to appear in the list
        try:
            self.page.wait_for_selector(self.TESTCASE_NAME, timeout=5000, state='visible')
        except PlaywrightTimeout:
            # If no test cases exist in the list, return False
            return False

        # Now get all test case names
        testcase_names = self.page.locator(self.TESTCASE_NAME).all_text_contents()
        return testcase_name in testcase_names

    def click_testcase_by_name(self, testcase_name: str):
        """Click on a test case by name to open edit modal"""
        testcases = self.page.locator(self.TESTCASE_ITEM).all()
        for tc in testcases:
            name_element = tc.locator(self.TESTCASE_NAME)
            if name_element.text_content() == testcase_name:
                tc.click()
                return
        raise Exception(f"Test case '{testcase_name}' not found")

    def testcase_has_feature(self, testcase_name: str, feature_name: str) -> bool:
        """
        Check if a specific test case has a specific feature associated with it.

        Args:
            testcase_name: The test case name to find
            feature_name: The feature name to check for

        Returns:
            True if the test case has the feature, False otherwise
        """
        from playwright.sync_api import TimeoutError as PlaywrightTimeout

        # Wait for at least one test case to appear
        try:
            self.page.wait_for_selector(self.TESTCASE_NAME, timeout=5000, state='visible')
        except PlaywrightTimeout:
            return False

        # Find the test case item by name
        testcases = self.page.locator(self.TESTCASE_ITEM).all()
        for tc in testcases:
            name_element = tc.locator(self.TESTCASE_NAME)
            if name_element.text_content() == testcase_name:
                # Found the test case, now check if it has the feature
                # Features are displayed as: <small>Features: Feature1, Feature2</small>
                features_element = tc.locator('small:has-text("Features:")')
                if features_element.count() > 0:
                    features_text = features_element.text_content()
                    # Check if the feature name is in the features text
                    return feature_name in features_text
                return False

        # Test case not found
        print(f"DEBUG: Test case '{testcase_name}' not found in list")
        return False
