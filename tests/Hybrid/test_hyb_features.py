import pytest

from page_objects.dashboard_page import DashboardPage
from page_objects.feature_page import FeaturePage


class TestFeaturesHyb:

    def test_edit_feature(self, authenticated_page, base_url, features_client):
        feature_json = features_client.create_feature(name="Test edit feature", description="Initial Description")
        feature_page = FeaturePage(authenticated_page)
        feature_id = feature_json['id']
        feature_page.navigate_to(base_url + FeaturePage.PAGE_URL.format(id=feature_id))
        feature_edit_page = feature_page.edit_feature()
        str_timestamp = str(authenticated_page.evaluate('Date.now()'))
        new_name = feature_json['name'] + str_timestamp
        new_description = feature_json['description'] + str_timestamp
        if feature_json['jira_link']:
            new_jira_link = feature_json['jira_link'] + '1'
        else:
            new_jira_link = 'http://jira.com/edit123'
        feature_list_page = feature_edit_page.edit_feature(new_name, new_description, new_jira_link)
        assert feature_list_page.feature_exists_by_name(new_name), f"Feature '{new_name}' not found in list"

    @pytest.mark.smoke
    def test_delete_feature(self, authenticated_page, base_url, features_client):
        str_timestamp = str(authenticated_page.evaluate('Date.now()'))
        feature_json = features_client.create_feature(name=f"Test delete feature {str_timestamp}",
                                                      description="Feature to delete")
        feature_page = FeaturePage(authenticated_page)
        feature_id = feature_json['id']
        feature_page.navigate_to(base_url + FeaturePage.PAGE_URL.format(id=feature_id))
        feature_edit_page = feature_page.edit_feature()
        feature_list_page = feature_edit_page.delete_feature()
        assert not feature_list_page.feature_exists_by_name(feature_json['name'])
