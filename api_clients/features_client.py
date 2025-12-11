from typing import List, Dict, Any, Optional
from api_clients.base_api_client import BaseAPIClient


class FeaturesClient(BaseAPIClient):
    """
    Features API client for CRUD operations on features.
    """

    def create_feature(
        self,
        name: str,
        description: str = "",
        jira_link: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Create a new feature.

        Args:
            name: Feature name (required)
            description: Feature description (optional)
            jira_link: Jira link (optional)

        Returns:
            Created feature data as dictionary

        Raises:
            requests.HTTPError: If creation fails
        """
        data = {
            'name': name,
            'description': description
        }
        if jira_link:
            data['jira_link'] = jira_link

        response = self.post('features/', json=data)
        response.raise_for_status()
        return response.json()

    def list_features(self) -> List[Dict[str, Any]]:
        """
        Get list of all features.

        Returns:
            List of feature dictionaries

        Raises:
            requests.HTTPError: If request fails
        """
        response = self.get('features/')
        response.raise_for_status()
        return response.json()

    def get_feature(self, feature_id: int) -> Dict[str, Any]:
        """
        Get a specific feature by ID.

        Args:
            feature_id: Feature ID

        Returns:
            Feature data as dictionary

        Raises:
            requests.HTTPError: If feature not found or request fails
        """
        response = self.get(f'features/{feature_id}/')
        response.raise_for_status()
        return response.json()

    def update_feature(
        self,
        feature_id: int,
        name: Optional[str] = None,
        description: Optional[str] = None,
        jira_link: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Update an existing feature (PATCH - partial update).

        Args:
            feature_id: Feature ID
            name: New name (optional)
            description: New description (optional)
            jira_link: New Jira link (optional)

        Returns:
            Updated feature data as dictionary

        Raises:
            requests.HTTPError: If update fails
        """
        data = {}
        if name is not None:
            data['name'] = name
        if description is not None:
            data['description'] = description
        if jira_link is not None:
            data['jira_link'] = jira_link

        response = self.patch(f'features/{feature_id}/', json=data)
        response.raise_for_status()
        return response.json()


    def delete_feature(self, feature_id: int) -> bool:
        """
        Delete a feature.

        Args:
            feature_id: Feature ID

        Returns:
            True if deletion was successful

        Raises:
            requests.HTTPError: If deletion fails
        """
        response = self.delete(f'features/{feature_id}/')
        response.raise_for_status()
        return response.status_code == 204

    def feature_exists(self, feature_id: int) -> bool:
        """
        Check if a feature exists.

        Args:
            feature_id: Feature ID

        Returns:
            True if feature exists, False otherwise
        """
        try:
            self.get_feature(feature_id)
            return True
        except:
            return False