from page_objects.base_page import BasePage


class TestRunPage(BasePage):
    __test__ = False  # Tell pytest this is not a test class

    # http://localhost:8000/testruns/97/
    PAGE_URL = "/testruns/{id}/"
    
    # Test run combines detail and edit on the same page
    TESTCASES_LIST = '[data-test="testcases-list"]'
    TESTCASE_ITEM = '[data-test="testcase-item"]'
    STATUS_SELECT = '[data-test="status-select"]'
    NOTES_TEXTAREA = '[data-test="notes-textarea"]'
    SAVE_BUTTON = '[data-test="submit-button"]'
    DELETE_BUTTON = '[data-test="delete-button"]'
    DELETE_MODAL_YES = '[data-test="confirm-modal-yes"]'
    DELETE_MODAL_NO = '[data-test="confirm-modal-no"]'

    def save_changes(self):
        """Save all changes to test run"""
        self.page.click(self.SAVE_BUTTON)
        from page_objects.testruns_list_page import TestRunsListPage
        return TestRunsListPage(self.page)

    def delete_testrun(self):
        """Delete the test run"""
        self.page.click(self.DELETE_BUTTON)
        self.page.click(self.DELETE_MODAL_YES)
        from page_objects.testruns_list_page import TestRunsListPage
        return TestRunsListPage(self.page)
