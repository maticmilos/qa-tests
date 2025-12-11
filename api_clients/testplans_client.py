from typing import List, Dict, Any, Optional
from api_clients.base_api_client import BaseAPIClient


class TestPlansClient(BaseAPIClient):
    """
    TestPlans API client for CRUD operations on test plans.
    """

    def create_testplan(
        self,
        name: str,
        description: str = "",
        testcases: Optional[List[int]] = None
    ) -> Dict[str, Any]:
        """
        Create a new test plan.

        Args:
            name: Test plan name (required)
            description: Test plan description (optional)
            testcases: List of test case IDs to include (optional)

        Returns:
            Created test plan data as dictionary

        Raises:
            requests.HTTPError: If creation fails
        """
        data = {
            'name': name,
            'description': description
        }
        if testcases:
            data['testcases'] = testcases

        response = self.post('testplans/', json=data)
        response.raise_for_status()
        return response.json()

    def list_testplans(self) -> List[Dict[str, Any]]:
        """
        Get list of all test plans.

        Returns:
            List of test plan dictionaries

        Raises:
            requests.HTTPError: If request fails
        """
        response = self.get('testplans/')
        response.raise_for_status()
        return response.json()

    def get_testplan(self, testplan_id: int) -> Dict[str, Any]:
        """
        Get a specific test plan by ID.

        Args:
            testplan_id: Test plan ID

        Returns:
            Test plan data as dictionary (includes testcase_names)

        Raises:
            requests.HTTPError: If test plan not found or request fails
        """
        response = self.get(f'testplans/{testplan_id}/')
        response.raise_for_status()
        return response.json()

    def update_testplan(
        self,
        testplan_id: int,
        name: Optional[str] = None,
        description: Optional[str] = None,
        testcases: Optional[List[int]] = None
    ) -> Dict[str, Any]:
        """
        Update an existing test plan (PATCH - partial update).

        Args:
            testplan_id: Test plan ID
            name: New name (optional)
            description: New description (optional)
            testcases: New list of test case IDs (optional)

        Returns:
            Updated test plan data as dictionary

        Raises:
            requests.HTTPError: If update fails
        """
        data = {}
        if name is not None:
            data['name'] = name
        if description is not None:
            data['description'] = description
        if testcases is not None:
            data['testcases'] = testcases

        response = self.patch(f'testplans/{testplan_id}/', json=data)
        response.raise_for_status()
        return response.json()

    def delete_testplan(self, testplan_id: int) -> bool:
        """
        Delete a test plan.

        Args:
            testplan_id: Test plan ID

        Returns:
            True if deletion was successful

        Raises:
            requests.HTTPError: If deletion fails
        """
        response = self.delete(f'testplans/{testplan_id}/')
        response.raise_for_status()
        return response.status_code == 204

    def testplan_exists(self, testplan_id: int) -> bool:
        """
        Check if a test plan exists.

        Args:
            testplan_id: Test plan ID

        Returns:
            True if test plan exists, False otherwise
        """
        try:
            self.get_testplan(testplan_id)
            return True
        except:
            return False

    def add_testcases_to_plan(self, testplan_id: int, testcase_ids: List[int]) -> Dict[str, Any]:
        """
        Add test cases to an existing test plan.

        Args:
            testplan_id: Test plan ID
            testcase_ids: List of test case IDs to add

        Returns:
            Updated test plan data

        Raises:
            requests.HTTPError: If update fails
        """
        # Get current testplan to preserve existing testcases
        testplan = self.get_testplan(testplan_id)
        current_testcases = [tc['id'] for tc in testplan.get('testcase_names', [])]

        # Combine with new testcases (remove duplicates)
        all_testcases = list(set(current_testcases + testcase_ids))

        return self.update_testplan(testplan_id, testcases=all_testcases)

    def remove_testcases_from_plan(self, testplan_id: int, testcase_ids: List[int]) -> Dict[str, Any]:
        """
        Remove test cases from a test plan.

        Args:
            testplan_id: Test plan ID
            testcase_ids: List of test case IDs to remove

        Returns:
            Updated test plan data

        Raises:
            requests.HTTPError: If update fails
        """
        # Get current testplan
        testplan = self.get_testplan(testplan_id)
        current_testcases = [tc['id'] for tc in testplan.get('testcase_names', [])]

        # Remove specified testcases
        remaining_testcases = [tc for tc in current_testcases if tc not in testcase_ids]

        return self.update_testplan(testplan_id, testcases=remaining_testcases)