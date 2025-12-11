from page_objects.base_page import BasePage


class TestCasePage(BasePage):
    __test__ = False  # Tell pytest this is not a test class

    # http://localhost:8000/testcases/97/
    PAGE_URL = "/testcases/{id}/"
    EDIT_BUTTON = '[data-test="edit-button"]'
    NAME_TEXT = '[data-test="testcase-name"]'
    DESCRIPTION_TEXT = '[data-test="testcase-description"]'
    STEPS_TEXT = '[data-test="testcase-steps"]'
    EXPECTED_TEXT = '[data-test="testcase-expected"]'

    def edit_testcase(self):
        self.page.click(self.EDIT_BUTTON)
        from page_objects.testcase_edit_page import TestCaseEditPage
        return TestCaseEditPage(self.page)
