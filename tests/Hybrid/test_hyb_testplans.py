import pytest

from page_objects.testplan_page import TestPlanPage


class TestPlansHyb:

    @pytest.mark.smoke
    def test_edit_testplan(self, authenticated_page, base_url, testplans_client):
        """Test editing a test plan using API for setup and GUI for edit"""
        testplan_json = testplans_client.create_testplan(
            name="Test edit testplan",
            description="Initial Description"
        )
        testplan_page = TestPlanPage(authenticated_page)
        testplan_id = testplan_json['id']
        testplan_page.navigate_to(base_url + TestPlanPage.PAGE_URL.format(id=testplan_id))
        testplan_edit_page = testplan_page.edit_testplan()

        str_timestamp = str(authenticated_page.evaluate('Date.now()'))
        new_name = testplan_json['name'] + str_timestamp
        new_description = testplan_json['description'] + str_timestamp

        testplan_list_page = testplan_edit_page.edit_testplan(new_name, new_description)
        assert testplan_list_page.testplan_exists_by_name(new_name), f"Test plan '{new_name}' not found"

    def test_delete_testplan(self, authenticated_page, base_url, testplans_client):
        """Test deleting a test plan using API for setup and GUI for delete"""
        str_timestamp = str(authenticated_page.evaluate('Date.now()'))
        testplan_json = testplans_client.create_testplan(
            name=f"Test delete testplan {str_timestamp}",
            description="Test plan to delete"
        )
        testplan_page = TestPlanPage(authenticated_page)
        testplan_id = testplan_json['id']
        testplan_page.navigate_to(base_url + TestPlanPage.PAGE_URL.format(id=testplan_id))
        testplan_edit_page = testplan_page.edit_testplan()
        testplan_list_page = testplan_edit_page.delete_testplan()
        assert not testplan_list_page.testplan_exists_by_name(testplan_json['name'])

    def test_create_testplan_with_testcase(self, authenticated_page, base_url, testcases_client):
        """Test creating a test plan with a test case association (API setup + GUI action)"""
        from page_objects.dashboard_page import DashboardPage
        from page_objects.testplan_create_page import TestPlanCreatePage

        # Step 1: Create a test case via API (setup)
        timestamp = authenticated_page.evaluate('Date.now()')
        testcase_name = f"Test Case {timestamp}"
        testcase_json = testcases_client.create_testcase(
            name=testcase_name,
            description=f"Test case for test plan {timestamp}"
        )

        # Step 2: Navigate to test plans and create a test plan via GUI
        dashboard = DashboardPage(authenticated_page)
        testplans_list_page = dashboard.navigate_to_test_plans()
        create_testplan_page = testplans_list_page.click_create_testplan()

        # Step 3: Create test plan with the test case selected
        testplan_name = f"Test Plan {timestamp}"
        testplan_description = f"Description {timestamp}"
        testplans_list_page = create_testplan_page.create_testplan(
            name=testplan_name,
            description=testplan_description,
            testcase_names=[testcase_name]
        )

        # Step 4: Verify test plan exists
        assert testplans_list_page.testplan_exists_by_name(testplan_name), \
            f"Test plan '{testplan_name}' not found"

        # Step 5: Navigate to the test plan detail page
        testplans_list_page.click_testplan_by_name(testplan_name)
        testplan_page = TestPlanPage(authenticated_page)

        # Step 6: Verify the test plan has the test case associated
        assert testplan_page.has_testcase(testcase_name), \
            f"Test plan does not have test case '{testcase_name}' associated"
