from page_objects.base_page import BasePage


class FeaturesListPage(BasePage):
    # http://localhost:8000/features/
    PAGE_URL = "/features/"
    # Locators
    ADD_FEATURE_BUTTON = '[data-test="add-feature-button"]'
    FEATURE_ITEM = '[data-test="feature-item"]'
    FEATURE_NAME = '[data-test="feature-name"]'
    FEATURE_DESCRIPTION = '[data-test="feature-description"]'
    FEATURE_JIRA_LINK = '[data-test="feature-jira-link"]'

    def click_add_feature(self):
        """Click the 'Create New Feature' button"""
        self.click(self.ADD_FEATURE_BUTTON)
        from page_objects.feature_create_page import FeatureCreatePage
        return FeatureCreatePage(self.page)

    def get_all_feature_items(self):
        """Get all feature items on the page"""
        return self.page.locator(self.FEATURE_ITEM).all()

    def get_feature_count(self):
        """Get the count of features in the list"""
        return self.page.locator(self.FEATURE_ITEM).count()

    def feature_exists_by_name(self, feature_name: str):
        """
        Check if a feature with given name exists in the list.

        Args:
            feature_name: The name of the feature to search for

        Returns:
            bool: True if feature exists, False otherwise
        """
        # Wait a bit for the list to load via JavaScript
        self.page.wait_for_timeout(1000)

        feature_names = self.page.locator(self.FEATURE_NAME).all_text_contents()
        return feature_name in feature_names

    def click_feature_by_name(self, feature_name: str):
        """
        Click on a feature by its name.

        Args:
            feature_name: The name of the feature to click
        """
        # Find the feature item that contains this name and click it
        features = self.page.locator(self.FEATURE_ITEM).all()
        for feature in features:
            name_element = feature.locator(self.FEATURE_NAME)
            if name_element.text_content() == feature_name:
                feature.click()
                break