import pytest
from playwright.sync_api import expect
from page_objects.dashboard_page import DashboardPage


class TestDashboard:

    def test_dashboard_loads_after_login(self, authenticated_page, base_url):
        """Test that dashboard loads correctly after login"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Verify we're on dashboard
        assert page.url == f"{base_url}/"

        # Verify dashboard is loaded
        assert dashboard.is_loaded()

        # Verify title
        assert dashboard.get_title_text() == "QA Dashboard"

        # Verify welcome card is visible
        assert dashboard.is_welcome_card_visible()

    def test_dashboard_has_all_navigation_cards(self, authenticated_page):
        """Test that dashboard displays all 4 navigation cards"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Verify all navigation links are visible
        expect(dashboard.locate(dashboard.LINK_TEST_CASES)).to_be_visible()
        expect(dashboard.locate(dashboard.LINK_TEST_PLANS)).to_be_visible()
        expect(dashboard.locate(dashboard.LINK_TEST_RUNS)).to_be_visible()
        expect(dashboard.locate(dashboard.LINK_FEATURES)).to_be_visible()

    @pytest.mark.smoke
    def test_dashboard_navigate_to_features(self, authenticated_page, base_url):
        """Test navigation from dashboard to Features page"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Click Features card
        dashboard.navigate_to_features()

        # Verify navigation to features page
        page.wait_for_url(f"{base_url}/features/", timeout=10000)
        assert "/features/" in page.url

    def test_dashboard_navigate_to_test_cases(self, authenticated_page, base_url):
        """Test navigation from dashboard to Test Cases page"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Click Test Cases card
        dashboard.navigate_to_test_cases()

        # Verify navigation
        page.wait_for_url(f"{base_url}/testcases/", timeout=10000)
        assert "/testcases/" in page.url

    @pytest.mark.smoke
    def test_dashboard_navigate_to_test_plans(self, authenticated_page, base_url):
        """Test navigation from dashboard to Test Plans page"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Click Test Plans card
        dashboard.navigate_to_test_plans()

        # Verify navigation
        page.wait_for_url(f"{base_url}/testplans/", timeout=10000)
        assert "/testplans/" in page.url

    def test_dashboard_navigate_to_test_runs(self, authenticated_page, base_url):
        """Test navigation from dashboard to Test Runs page"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Click Test Runs card
        dashboard.navigate_to_test_runs()

        # Verify navigation
        page.wait_for_url(f"{base_url}/testruns/", timeout=10000)
        assert "/testruns/" in page.url