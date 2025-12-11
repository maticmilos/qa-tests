import pytest

from page_objects.testcase_page import TestCasePage


class TestCasesHyb:

    def test_edit_testcase(self, authenticated_page, base_url, testcases_client):
        """Test editing a test case using API for setup and GUI for edit"""
        testcase_json = testcases_client.create_testcase(
            name="Test edit testcase",
            description="Initial Description"
        )
        testcase_page = TestCasePage(authenticated_page)
        testcase_id = testcase_json['id']
        testcase_page.navigate_to(base_url + TestCasePage.PAGE_URL.format(id=testcase_id))
        testcase_edit_page = testcase_page.edit_testcase()

        str_timestamp = str(authenticated_page.evaluate('Date.now()'))
        new_name = testcase_json['name'] + str_timestamp
        new_description = testcase_json['description'] + str_timestamp

        testcase_list_page = testcase_edit_page.edit_testcase(new_name, new_description)
        assert testcase_list_page.testcase_exists_by_name(new_name), f"Test case '{new_name}' not found"

    def test_delete_testcase(self, authenticated_page, base_url, testcases_client):
        """Test deleting a test case using API for setup and GUI for delete"""
        str_timestamp = str(authenticated_page.evaluate('Date.now()'))
        testcase_json = testcases_client.create_testcase(
            name=f"Test delete testcase {str_timestamp}",
            description="Test case to delete"
        )
        testcase_page = TestCasePage(authenticated_page)
        testcase_id = testcase_json['id']
        testcase_page.navigate_to(base_url + TestCasePage.PAGE_URL.format(id=testcase_id))
        testcase_edit_page = testcase_page.edit_testcase()
        testcase_list_page = testcase_edit_page.delete_testcase()
        assert not testcase_list_page.testcase_exists_by_name(testcase_json['name'])

    @pytest.mark.smoke
    def test_create_testcase_with_feature(self, authenticated_page, base_url, features_client):
        """Test creating a test case with a feature association (API setup + GUI action)"""
        from page_objects.dashboard_page import DashboardPage
        from page_objects.testcase_create_page import TestCaseCreatePage

        # Step 1: Create a feature via API (setup)
        timestamp = authenticated_page.evaluate('Date.now()')
        feature_name = f"Feature {timestamp}"
        features_client.create_feature(
            name=feature_name,
            description=f"Feature for test case {timestamp}"
        )

        # Step 2: Navigate to test cases and create a test case via GUI
        dashboard = DashboardPage(authenticated_page)
        testcases_list_page = dashboard.navigate_to_test_cases()
        create_testcase_page = testcases_list_page.click_create_testcase()

        # Step 3: Create test case with the feature selected
        testcase_name = f"Test Case {timestamp}"
        testcase_description = f"Description {timestamp}"
        create_testcase_page.create_testcase(
            name=testcase_name,
            description=testcase_description,
            feature_names=[feature_name]
        )

        # Step 4: Verify test case exists
        assert testcases_list_page.testcase_exists_by_name(testcase_name), \
            f"Test case '{testcase_name}' not found"

        # Step 5: Verify the test case has the feature associated
        assert testcases_list_page.testcase_has_feature(testcase_name, feature_name), \
            f"Test case '{testcase_name}' does not have feature '{feature_name}' associated"
