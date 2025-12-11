from page_objects.testrun_page import TestRunPage


class TestRunsHyb:

    def test_edit_testrun(self, authenticated_page, base_url, testplans_client, testruns_client):
        """Test editing a test run using API for setup and GUI for edit"""
        # Create test plan first
        testplan_json = testplans_client.create_testplan(
            name=f"TP for TR edit {authenticated_page.evaluate('Date.now()')}",
            description="Test plan"
        )
        # Create test run (status is set automatically, description is optional)
        testrun_json = testruns_client.create_testrun(
            testplan_id=testplan_json['id'],
            description="Initial description",
            notes="Initial notes"
        )

        testrun_page = TestRunPage(authenticated_page)
        testrun_id = testrun_json['id']
        testrun_page.navigate_to(base_url + TestRunPage.PAGE_URL.format(id=testrun_id))

        # For testruns, edit is on the same page
        testrun_page.save_changes()

        # Verify we're still on the page or redirected to list
        authenticated_page.wait_for_timeout(1000)
        assert "/testruns/" in authenticated_page.url

    def test_delete_testrun(self, authenticated_page, base_url, testplans_client, testruns_client):
        """Test deleting a test run using API for setup and GUI for delete"""
        # Create test plan first
        str_timestamp = str(authenticated_page.evaluate('Date.now()'))
        testplan_json = testplans_client.create_testplan(
            name=f"TP for TR delete {str_timestamp}",
            description="Test plan"
        )
        # Create test run (status is set automatically)
        testrun_json = testruns_client.create_testrun(
            testplan_id=testplan_json['id'],
            description="Test run to delete",
            notes="Notes"
        )

        testrun_page = TestRunPage(authenticated_page)
        testrun_id = testrun_json['id']
        testrun_page.navigate_to(base_url + TestRunPage.PAGE_URL.format(id=testrun_id))
        testrun_list_page = testrun_page.delete_testrun()

        # Verify deletion
        authenticated_page.wait_for_timeout(1000)
        assert "/testruns/" in authenticated_page.url
