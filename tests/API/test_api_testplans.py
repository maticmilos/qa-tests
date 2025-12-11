import pytest


class TestPlansAPI:
    """Simplified API tests - only essential CRUD operations"""

    def test_create_testplan(self, testplans_client):
        testplan = testplans_client.create_testplan(name="Test Plan", description="Desc")
        assert testplan['name'] == "Test Plan"
        assert 'id' in testplan

    def test_list_testplans(self, testplans_client):
        testplans = testplans_client.list_testplans()
        assert isinstance(testplans, list)

    @pytest.mark.smoke
    def test_get_testplan(self, testplans_client):
        created = testplans_client.create_testplan(name="TP to Get")
        retrieved = testplans_client.get_testplan(created['id'])
        assert retrieved['id'] == created['id']

    def test_update_testplan(self, testplans_client):
        testplan = testplans_client.create_testplan(name="Original")
        updated = testplans_client.update_testplan(testplan['id'], name="Updated")
        assert updated['name'] == "Updated"

    def test_delete_testplan(self, testplans_client):
        testplan = testplans_client.create_testplan(name="To Delete")
        assert testplans_client.delete_testplan(testplan['id'])
        assert not testplans_client.testplan_exists(testplan['id'])