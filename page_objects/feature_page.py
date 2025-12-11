from page_objects.base_page import BasePage


class FeaturePage(BasePage):
    # http://localhost:8000/features/97/
    PAGE_URL = "/features/{id}/"
    EDIT_BUTTON = '[data-test="edit-button"]'
    DESCRIPTION_TEXT = '[data-test="feature-description"]'
    JIRA_LINK = '[data-test="feature-jira-link"]'

    def edit_feature(self):
        self.page.click(self.EDIT_BUTTON)
        from page_objects.feature_edit_page import FeatureEditPage
        return FeatureEditPage(self.page)