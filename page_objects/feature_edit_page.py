import time

from playwright.sync_api import expect

from page_objects.base_page import BasePage

class FeatureEditPage(BasePage):
    # http://localhost:8000/features/97/
    PAGE_URL = "/features/{id}/"

    # Locators
    NAME_INPUT = '[data-test="feature-name-input"]'
    DESCRIPTION_INPUT = '[data-test="feature-description-input"]'
    JIRA_INPUT = '[data-test="feature-jira-input"]'
    SUBMIT_BUTTON = '[data-test="submit-button"]'
    CANCEL_BUTTON = '[data-test="cancel-button"]'
    DELETE_BUTTON = '[data-test="delete-button"]'
    DELETE_MODAL_YES = '[data-test="confirm-modal-yes"]'
    DELETE_MODAL_NO = '[data-test="confirm-modal-no"]'

    def edit_feature(self, name: str, description: str, jira: str):
        if name:
            self.fill(self.NAME_INPUT, name)
        if description:
            self.fill(self.DESCRIPTION_INPUT, description)
        if jira:
            self.fill(self.JIRA_INPUT, jira)
        self.click(self.SUBMIT_BUTTON)
        from page_objects.features_list_page import FeaturesListPage
        return FeaturesListPage(self.page)

    def delete_feature(self):
        self.click(self.DELETE_BUTTON)

        self.click(self.DELETE_MODAL_YES)

        from page_objects.features_list_page import FeaturesListPage
        return FeaturesListPage(self.page)