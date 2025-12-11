from page_objects.base_page import BasePage
from page_objects.features_list_page import FeaturesListPage
from page_objects.testcases_list_page import TestCasesListPage
from page_objects.testplans_list_page import TestPlansListPage
from page_objects.testruns_list_page import TestRunsListPage


class DashboardPage(BasePage):
    # Locators
    TITLE = '[data-test="dashboard-title"]'
    WELCOME_CARD = '[data-test="welcome-card"]'
    LINK_TEST_CASES = '[data-test="dashboard-link-test-cases"]'
    LINK_TEST_PLANS = '[data-test="dashboard-link-test-plans"]'
    LINK_TEST_RUNS = '[data-test="dashboard-link-test-runs"]'
    LINK_FEATURES = '[data-test="dashboard-link-features"]'

    def is_loaded(self):
        """Check if dashboard page is loaded"""
        return self.locate(self.TITLE).is_visible()

    def get_title_text(self):
        """Get dashboard title text"""
        return self.locate(self.TITLE).text_content()

    def is_welcome_card_visible(self):
        """Check if welcome card is visible"""
        return self.locate(self.WELCOME_CARD).is_visible()

    def navigate_to_test_cases(self):
        """Navigate to Test Cases page"""
        self.click(self.LINK_TEST_CASES)
        return TestCasesListPage(self.page)

    def navigate_to_test_plans(self):
        """Navigate to Test Plans page"""
        self.click(self.LINK_TEST_PLANS)
        return TestPlansListPage(self.page)

    def navigate_to_test_runs(self):
        """Navigate to Test Runs page"""
        self.click(self.LINK_TEST_RUNS)
        return TestRunsListPage(self.page)

    def navigate_to_features(self):
        """Navigate to Features page"""
        self.click(self.LINK_FEATURES)
        return FeaturesListPage(self.page)