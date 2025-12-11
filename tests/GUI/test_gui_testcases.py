import pytest
from playwright.sync_api import expect
from page_objects.dashboard_page import DashboardPage
from page_objects.testcases_list_page import TestCasesListPage
from page_objects.testcase_create_page import TestCaseCreatePage


class TestCasesGUI:

    def test_navigate_to_testcases(self, authenticated_page, base_url):
        """Test navigating to test cases list from dashboard"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Navigate to test cases
        testcases_list_page = dashboard.navigate_to_test_cases()

        # Verify URL
        page.wait_for_url(base_url + testcases_list_page.PAGE_URL, timeout=10000)
        assert "/testcases/" in page.url

        # Verify Add Test Case button is visible
        expect(testcases_list_page.locate(testcases_list_page.ADD_BUTTON)).to_be_visible()

    @pytest.mark.smoke
    def test_create_testcase(self, authenticated_page, base_url):
        """Test creating a test case"""
        page = authenticated_page
        dashboard = DashboardPage(page)
        testcases_list_page = dashboard.navigate_to_test_cases()
        create_testcase_page: TestCaseCreatePage = testcases_list_page.click_create_testcase()

        # Prepare test data
        timestamp = page.evaluate('Date.now()')
        testcase_name = f"Test Case {timestamp}"
        testcase_description = f"Description {timestamp}"

        create_testcase_page.create_testcase(testcase_name, testcase_description)

        assert testcases_list_page.testcase_exists_by_name(testcase_name), f"Test case '{testcase_name}' not found"


