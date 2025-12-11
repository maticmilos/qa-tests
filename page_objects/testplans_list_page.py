from page_objects.base_page import BasePage


class TestPlansListPage(BasePage):
    __test__ = False  # Tell pytest this is not a test class

    """Page object for Test Plans list page"""
    # http://localhost:8000/testplans/
    PAGE_URL = "/testplans/"

    # Locators
    ADD_BUTTON = '[data-test="add-testplan-button"]'
    TESTPLAN_ITEM = 'ul#testplans-list li'
    TESTPLAN_NAME = '[data-test="testplan-name"]'

    # Create form
    FORM_NAME = '#testplan-name'
    FORM_DESCRIPTION = '#testplan-description'
    FORM_SUBMIT = '#add-testplan-form button[type="submit"]'

    # Edit modal
    EDIT_MODAL = '#editModal'
    EDIT_NAME = '#edit-testplan-name'
    EDIT_DESCRIPTION = '#edit-testplan-description'
    EDIT_SUBMIT = '#edit-testplan-form button[type="submit"]'
    DELETE_BUTTON = '#delete-testplan-btn'
    MODAL_CLOSE = '.close'

    def click_add_testplan(self):
        """Click the add test plan button to show create form"""
        self.click(self.ADD_BUTTON)

    def click_create_testplan(self):
        """Navigate to test plan create page"""
        self.page.locator(self.ADD_BUTTON).click()
        from page_objects.testplan_create_page import TestPlanCreatePage
        return TestPlanCreatePage(self.page)

    def create_testplan(self, name: str, description: str = ""):
        """Create a new test plan"""
        self.click_add_testplan()
        self.fill(self.FORM_NAME, name)
        if description:
            self.fill(self.FORM_DESCRIPTION, description)
        self.click(self.FORM_SUBMIT)

    def testplan_exists_by_name(self, testplan_name: str) -> bool:
        """Check if test plan exists in the list by name"""
        from playwright.sync_api import TimeoutError as PlaywrightTimeout

        # Wait for at least one test plan to appear in the list
        try:
            self.page.wait_for_selector(self.TESTPLAN_NAME, timeout=5000, state='visible')
        except PlaywrightTimeout:
            # If no test plans exist in the list, return False
            return False

        # Now get all test plan names
        testplan_names = self.page.locator(self.TESTPLAN_NAME).all_text_contents()
        return testplan_name in testplan_names

    def click_testplan_by_name(self, testplan_name: str):
        """Click on a test plan by name to open edit modal"""
        # Wait for JavaScript to load
        testplans = self.page.locator(self.TESTPLAN_ITEM).all()
        for tp in testplans:
            name_element = tp.locator(self.TESTPLAN_NAME)
            if name_element.text_content() == testplan_name:
                tp.click()
                return
        raise Exception(f"Test plan '{testplan_name}' not found")

    def update_testplan(self, name: str = None, description: str = None):
        """Update test plan fields in edit modal"""
        if name is not None:
            self.locate(self.EDIT_NAME).fill(name)
        if description is not None:
            self.locate(self.EDIT_DESCRIPTION).fill(description)
        self.click(self.EDIT_SUBMIT)

    def delete_testplan(self):
        """Delete the currently open test plan in edit modal"""
        self.click(self.DELETE_BUTTON)
        # Wait for confirmation dialog
        self.page.wait_for_timeout(500)
        # Click OK on confirmation (browser's native confirm)
        self.page.on("dialog", lambda dialog: dialog.accept())
        # Wait for deletion to complete
        self.page.wait_for_timeout(1000)

    def is_edit_modal_visible(self) -> bool:
        """Check if edit modal is displayed"""
        return self.locate(self.EDIT_MODAL).is_visible()