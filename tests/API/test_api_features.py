import pytest
import allure


@allure.feature("Features API")
class TestFeaturesAPI:
    """Simplified API tests - only essential CRUD operations"""

    @pytest.mark.smoke
    @allure.story("Create Feature")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("API: Create new feature")
    @allure.description("Test verifies that a new feature can be created via API")
    def test_create_feature(self, features_client):
        with allure.step("Create feature via API"):
            feature = features_client.create_feature(name="Test Feature", description="Desc")

        with allure.step("Verify feature name"):
            assert feature['name'] == "Test Feature"

        with allure.step("Verify feature has ID"):
            assert 'id' in feature

    @allure.story("List Features")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("API: Get list of all features")
    @allure.description("Test verifies that all features can be retrieved via API")
    def test_list_features(self, features_client):
        with allure.step("Get list of features"):
            features = features_client.list_features()

        with allure.step("Verify response is a list"):
            assert isinstance(features, list)

    @pytest.mark.smoke
    @allure.story("Get Feature")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("API: Get feature by ID")
    @allure.description("Test verifies that a specific feature can be retrieved by ID")
    def test_get_feature(self, features_client):
        with allure.step("Create a feature"):
            created = features_client.create_feature(name="Feature to Get")

        with allure.step(f"Retrieve feature by ID: {created['id']}"):
            retrieved = features_client.get_feature(created['id'])

        with allure.step("Verify retrieved feature matches created"):
            assert retrieved['id'] == created['id']

    @allure.story("Update Feature")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("API: Update existing feature")
    @allure.description("Test verifies that feature can be updated via API")
    def test_update_feature(self, features_client):
        with allure.step("Create feature with original name"):
            feature = features_client.create_feature(name="Original")

        with allure.step("Update feature name"):
            updated = features_client.update_feature(feature['id'], name="Updated")

        with allure.step("Verify feature name was updated"):
            assert updated['name'] == "Updated"

    @allure.story("Delete Feature")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("API: Delete feature")
    @allure.description("Test verifies that feature can be deleted via API")
    def test_delete_feature(self, features_client):
        with allure.step("Create feature to delete"):
            feature = features_client.create_feature(name="To Delete")

        with allure.step("Delete the feature"):
            assert features_client.delete_feature(feature['id'])

        with allure.step("Verify feature no longer exists"):
            assert not features_client.feature_exists(feature['id'])