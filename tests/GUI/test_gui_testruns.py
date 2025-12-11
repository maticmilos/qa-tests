import pytest
from playwright.sync_api import expect
from page_objects.dashboard_page import DashboardPage
from page_objects.testruns_list_page import TestRunsListPage
from page_objects.testrun_create_page import TestRunCreatePage


class TestRunsGUI:

    def test_navigate_to_testruns(self, authenticated_page, base_url, testplans_client):
        """Test navigating to test runs list from dashboard"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Navigate to test runs
        testruns_list_page = dashboard.navigate_to_test_runs()

        # Verify URL
        page.wait_for_url(base_url + testruns_list_page.PAGE_URL, timeout=10000)
        assert "/testruns/" in page.url

        # Verify Add Test Run button is visible
        expect(testruns_list_page.locate(testruns_list_page.ADD_BUTTON)).to_be_visible()

    @pytest.mark.smoke
    def test_create_testrun(self, authenticated_page, base_url, testplans_client):
        """Test creating a test run"""
        # Create a test plan first (required for test run)
        testplan = testplans_client.create_testplan(
            name=f"TP for TR {authenticated_page.evaluate('Date.now()')}",
            description="Test plan for test run"
        )

        page = authenticated_page
        dashboard = DashboardPage(page)
        testruns_list_page = dashboard.navigate_to_test_runs()
        create_testrun_page: TestRunCreatePage = testruns_list_page.click_create_testrun()

        create_testrun_page.create_testrun(testplan['name'])
        assert testruns_list_page.testrun_exists_by_partial_name(testplan['name']), \
            f"Test run for test plan '{testplan['name']}' not found"
