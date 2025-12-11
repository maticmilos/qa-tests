import pytest


class TestCasesAPI:
    """Simplified API tests - only essential CRUD operations"""

    @pytest.mark.smoke
    def test_create_testcase(self, testcases_client):
        testcase = testcases_client.create_testcase(name="Test Case", description="Desc")
        assert testcase['name'] == "Test Case"
        assert 'id' in testcase

    @pytest.mark.smoke
    def test_list_testcases(self, testcases_client):
        testcases = testcases_client.list_testcases()
        assert isinstance(testcases, list)


    def test_get_testcase(self, testcases_client):
        created = testcases_client.create_testcase(name="TC to Get")
        retrieved = testcases_client.get_testcase(created['id'])
        assert retrieved['id'] == created['id']

    def test_update_testcase(self, testcases_client):
        testcase = testcases_client.create_testcase(name="Original")
        updated = testcases_client.update_testcase(testcase['id'], name="Updated")
        assert updated['name'] == "Updated"

    def test_delete_testcase(self, testcases_client):
        testcase = testcases_client.create_testcase(name="To Delete")
        assert testcases_client.delete_testcase(testcase['id'])
        assert not testcases_client.testcase_exists(testcase['id'])