from page_objects.base_page import BasePage


class FeatureCreatePage(BasePage):
    # http://localhost:8000/testcases/create
    PAGE_URL = "/features/create/"
    # Locators
    NAME_INPUT = '[data-test="feature-name-input"]'
    DESCRIPTION_INPUT = '[data-test="feature-description-input"]'
    JIRA_INPUT = '[data-test="feature-jira-input"]'
    SUBMIT_BUTTON = '[data-test="submit-button"]'
    CANCEL_BUTTON = '[data-test="cancel-button"]'

    def fill_name(self, name: str):
        """Fill the feature name input"""
        self.fill(self.NAME_INPUT, name)

    def fill_description(self, description: str):
        """Fill the feature description textarea"""
        self.fill(self.DESCRIPTION_INPUT, description)

    def fill_jira_link(self, jira_link: str):
        """Fill the feature Jira link input"""
        self.fill(self.JIRA_INPUT, jira_link)

    def click_cancel(self):
        """Click the cancel button"""
        self.click(self.CANCEL_BUTTON)
        from page_objects.features_list_page import FeaturesListPage
        return FeaturesListPage(self.page)

    def create_feature(self, name: str, description: str = "", jira_link: str = ""):
        """
        Complete helper method to create a feature.

        Args:
            name: Feature name (required)
            description: Feature description (optional)
            jira_link: Jira link (optional)
        """
        self.fill_name(name)
        if description:
            self.fill_description(description)
        if jira_link:
            self.fill_jira_link(jira_link)
        self.click(self.SUBMIT_BUTTON)
        # avoid circular imports
        from page_objects.features_list_page import FeaturesListPage
        return FeaturesListPage(self.page)
