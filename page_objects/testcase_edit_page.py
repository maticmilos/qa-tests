from page_objects.base_page import BasePage


class TestCaseEditPage(BasePage):
    # http://localhost:8000/testcases/97/
    PAGE_URL = "/testcases/{id}/"

    # Locators
    NAME_INPUT = '[data-test="testcase-name-input"]'
    DESCRIPTION_INPUT = '[data-test="testcase-description-input"]'
    STEPS_INPUT = '[data-test="testcase-steps-input"]'
    EXPECTED_INPUT = '[data-test="testcase-expected-input"]'
    FEATURES_SELECT = '[data-test="testcase-features-select"]'
    SUBMIT_BUTTON = '[data-test="submit-button"]'
    CANCEL_BUTTON = '[data-test="cancel-button"]'
    DELETE_BUTTON = '[data-test="delete-button"]'
    DELETE_MODAL_YES = '[data-test="confirm-modal-yes"]'
    DELETE_MODAL_NO = '[data-test="confirm-modal-no"]'

    def edit_testcase(self, name: str = None, description: str = None, steps: str = None, expected: str = None):
        """Edit test case fields"""
        if name:
            self.fill(self.NAME_INPUT, name)
        if description:
            self.fill(self.DESCRIPTION_INPUT, description)
        if steps:
            self.fill(self.STEPS_INPUT, steps)
        if expected:
            self.fill(self.EXPECTED_INPUT, expected)
        self.click(self.SUBMIT_BUTTON)
        from page_objects.testcases_list_page import TestCasesListPage
        return TestCasesListPage(self.page)

    def delete_testcase(self):
        """Delete the test case"""
        self.click(self.DELETE_BUTTON)
        self.click(self.DELETE_MODAL_YES)
        from page_objects.testcases_list_page import TestCasesListPage
        return TestCasesListPage(self.page)
