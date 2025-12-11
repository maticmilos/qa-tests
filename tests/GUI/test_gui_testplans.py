import pytest
from playwright.sync_api import expect
from page_objects.dashboard_page import DashboardPage
from page_objects.testplans_list_page import TestPlansListPage
from page_objects.testplan_create_page import TestPlanCreatePage


class TestPlansGUI:

    def test_navigate_to_testplans(self, authenticated_page, base_url):
        """Test navigating to test plans list from dashboard"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Navigate to test plans
        testplans_list_page = dashboard.navigate_to_test_plans()

        # Verify URL
        page.wait_for_url(base_url + testplans_list_page.PAGE_URL, timeout=10000)
        assert "/testplans/" in page.url

        # Verify Add Test Plan button is visible
        expect(testplans_list_page.locate(testplans_list_page.ADD_BUTTON)).to_be_visible()

    @pytest.mark.smoke
    def test_create_testplan(self, authenticated_page, base_url):
        """Test creating a test plan"""
        page = authenticated_page
        dashboard = DashboardPage(page)
        testplans_list_page = dashboard.navigate_to_test_plans()
        create_testplan_page: TestPlanCreatePage = testplans_list_page.click_create_testplan()

        # Prepare test data
        timestamp = page.evaluate('Date.now()')
        testplan_name = f"Test Plan {timestamp}"
        testplan_description = f"Description {timestamp}"

        create_testplan_page.create_testplan(testplan_name, testplan_description)

        assert testplans_list_page.testplan_exists_by_name(testplan_name), f"Test plan '{testplan_name}' not found"
