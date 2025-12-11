from typing import List, Dict, Any, Optional
from api_clients.base_api_client import BaseAPIClient


class TestCasesClient(BaseAPIClient):
    """
    TestCases API client for CRUD operations on test cases.
    """

    def create_testcase(
        self,
        name: str,
        description: str = "",
        jira_link: Optional[str] = None,
        features: Optional[List[int]] = None
    ) -> Dict[str, Any]:
        """
        Create a new test case.

        Args:
            name: Test case name (required)
            description: Test case description (optional)
            jira_link: Jira link (optional)
            features: List of feature IDs to associate (optional)

        Returns:
            Created test case data as dictionary

        Raises:
            requests.HTTPError: If creation fails
        """
        data = {
            'name': name,
            'description': description
        }
        if jira_link:
            data['jira_link'] = jira_link
        if features:
            data['features'] = features

        response = self.post('testcases/', json=data)
        response.raise_for_status()
        return response.json()

    def list_testcases(self) -> List[Dict[str, Any]]:
        """
        Get list of all test cases.

        Returns:
            List of test case dictionaries

        Raises:
            requests.HTTPError: If request fails
        """
        response = self.get('testcases/')
        response.raise_for_status()
        return response.json()

    def get_testcase(self, testcase_id: int) -> Dict[str, Any]:
        """
        Get a specific test case by ID.

        Args:
            testcase_id: Test case ID

        Returns:
            Test case data as dictionary

        Raises:
            requests.HTTPError: If test case not found or request fails
        """
        response = self.get(f'testcases/{testcase_id}/')
        response.raise_for_status()
        return response.json()

    def update_testcase(
        self,
        testcase_id: int,
        name: Optional[str] = None,
        description: Optional[str] = None,
        jira_link: Optional[str] = None,
        features: Optional[List[int]] = None
    ) -> Dict[str, Any]:
        """
        Update an existing test case (PATCH - partial update).

        Args:
            testcase_id: Test case ID
            name: New name (optional)
            description: New description (optional)
            jira_link: New Jira link (optional)
            features: New list of feature IDs (optional)

        Returns:
            Updated test case data as dictionary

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
        if features is not None:
            data['features'] = features

        response = self.patch(f'testcases/{testcase_id}/', json=data)
        response.raise_for_status()
        return response.json()

    def delete_testcase(self, testcase_id: int) -> bool:
        """
        Delete a test case.

        Args:
            testcase_id: Test case ID

        Returns:
            True if deletion was successful

        Raises:
            requests.HTTPError: If deletion fails
        """
        response = self.delete(f'testcases/{testcase_id}/')
        response.raise_for_status()
        return response.status_code == 204

    def testcase_exists(self, testcase_id: int) -> bool:
        """
        Check if a test case exists.

        Args:
            testcase_id: Test case ID

        Returns:
            True if test case exists, False otherwise
        """
        try:
            self.get_testcase(testcase_id)
            return True
        except:
            return False

    def add_features_to_testcase(self, testcase_id: int, feature_ids: List[int]) -> Dict[str, Any]:
        """
        Add features to an existing test case.

        Args:
            testcase_id: Test case ID
            feature_ids: List of feature IDs to add

        Returns:
            Updated test case data

        Raises:
            requests.HTTPError: If update fails
        """
        # Get current testcase to preserve existing features
        testcase = self.get_testcase(testcase_id)
        current_features = [f['id'] for f in testcase.get('feature_names', [])] if isinstance(testcase.get('feature_names', []), list) and len(testcase.get('feature_names', [])) > 0 and isinstance(testcase['feature_names'][0], dict) else testcase.get('features', [])

        # Combine with new features (remove duplicates)
        all_features = list(set(current_features + feature_ids))

        return self.update_testcase(testcase_id, features=all_features)