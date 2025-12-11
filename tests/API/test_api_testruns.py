import pytest


class TestRunsAPI:
    """Simplified API tests - only essential CRUD operations"""

    @pytest.mark.smoke
    def test_create_testrun(self, testruns_client, testplans_client, testcases_client):
        testcase = testcases_client.create_testcase(name="TC for TR")
        testplan = testplans_client.create_testplan(name="TP for TR", testcases=[testcase['id']])
        testrun = testruns_client.create_testrun(testplan_id=testplan['id'])
        assert 'id' in testrun
        assert testrun['testplan'] == testplan['id']

    def test_list_testruns(self, testruns_client):
        testruns = testruns_client.list_testruns()
        assert isinstance(testruns, list)

    def test_get_testrun(self, testruns_client, testplans_client, testcases_client):
        testcase = testcases_client.create_testcase(name="TC for Get")
        testplan = testplans_client.create_testplan(name="TP for Get", testcases=[testcase['id']])
        created = testruns_client.create_testrun(testplan_id=testplan['id'])
        retrieved = testruns_client.get_testrun(created['id'])
        assert retrieved['id'] == created['id']

    def test_update_testrun(self, testruns_client, testplans_client, testcases_client):
        testcase = testcases_client.create_testcase(name="TC for Update")
        testplan = testplans_client.create_testplan(name="TP for Update", testcases=[testcase['id']])
        testrun = testruns_client.create_testrun(testplan_id=testplan['id'])
        updated = testruns_client.update_testrun(testrun['id'], status="PASSED")
        assert updated['status'] == "PASSED"

    def test_delete_testrun(self, testruns_client, testplans_client, testcases_client):
        testcase = testcases_client.create_testcase(name="TC for Delete")
        testplan = testplans_client.create_testplan(name="TP for Delete", testcases=[testcase['id']])
        testrun = testruns_client.create_testrun(testplan_id=testplan['id'])
        assert testruns_client.delete_testrun(testrun['id'])
        assert not testruns_client.testrun_exists(testrun['id'])