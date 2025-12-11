from page_objects.base_page import BasePage


class TestPlanEditPage(BasePage):
    # http://localhost:8000/testplans/97/
    PAGE_URL = "/testplans/{id}/"

    # Locators
    NAME_INPUT = '[data-test="testplan-name-input"]'
    DESCRIPTION_INPUT = '[data-test="testplan-description-input"]'
    TESTCASES_SELECT = '[data-test="testplan-testcases-select"]'
    SUBMIT_BUTTON = '[data-test="submit-button"]'
    CANCEL_BUTTON = '[data-test="cancel-button"]'
    DELETE_BUTTON = '[data-test="delete-button"]'
    DELETE_MODAL_YES = '[data-test="confirm-modal-yes"]'
    DELETE_MODAL_NO = '[data-test="confirm-modal-no"]'

    def edit_testplan(self, name: str = None, description: str = None):
        """Edit test plan fields"""
        if name:
            self.fill(self.NAME_INPUT, name)
        if description:
            self.fill(self.DESCRIPTION_INPUT, description)
        self.click(self.SUBMIT_BUTTON)
        from page_objects.testplans_list_page import TestPlansListPage
        return TestPlansListPage(self.page)

    def delete_testplan(self):
        """Delete the test plan"""
        self.click(self.DELETE_BUTTON)
        self.click(self.DELETE_MODAL_YES)
        from page_objects.testplans_list_page import TestPlansListPage
        return TestPlansListPage(self.page)
