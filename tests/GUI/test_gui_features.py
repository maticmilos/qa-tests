import pytest
from playwright.sync_api import expect
from page_objects.dashboard_page import DashboardPage
from page_objects.features_list_page import FeaturesListPage
from page_objects.feature_create_page import FeatureCreatePage


class TestFeatures:

    def test_navigate_to_features_from_dashboard(self, authenticated_page, base_url):
        """Test navigating to features list from dashboard"""
        page = authenticated_page
        dashboard = DashboardPage(page)

        # Navigate to features
        features_list_page = dashboard.navigate_to_features()

        # Verify URL
        page.wait_for_url(base_url + features_list_page.PAGE_URL, timeout=10000)
        assert "/features/" in page.url

        # Verify Add Feature button is visible
        expect(features_list_page.locate(features_list_page.ADD_FEATURE_BUTTON)).to_be_visible()

    @pytest.mark.smoke
    def test_create_feature(self, authenticated_page, base_url):
        """Test creating a feature with all fields filled"""
        page = authenticated_page
        dasboard_page = DashboardPage(page)
        features_list_page = dasboard_page.navigate_to_features()
        create_feature_page: FeatureCreatePage = features_list_page.click_add_feature()

        # Prepare test data
        timestamp = page.evaluate('Date.now()')
        feature_name = f"Full Feature {timestamp}"
        feature_description = f"This is a test feature {timestamp}"
        feature_jira = "https://jira.com/TEST-123"

        create_feature_page.create_feature(feature_name, feature_description, feature_jira)

        assert features_list_page.feature_exists_by_name(feature_name), f"Feature '{feature_name}' not found in list"


