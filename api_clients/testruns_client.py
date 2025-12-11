from typing import List, Dict, Any, Optional
from api_clients.base_api_client import BaseAPIClient


class TestRunsClient(BaseAPIClient):
    """
    TestRuns API client for CRUD operations on test runs.

    Note: Creating a TestRun automatically creates TestRunCase instances
    for each test case in the associated test plan.
    """

    def create_testrun(
        self,
        testplan_id: int,
        description: str = "",
        notes: str = ""
    ) -> Dict[str, Any]:
        """
        Create a new test run.

        This will automatically:
        1. Set executed_by to the authenticated user
        2. Set executed_at to current timestamp
        3. Generate name as "Run - {TestPlan Name} - {DD/MM/YYYY HH:MM}"
        4. Create TestRunCase for each test case in the test plan (status=PENDING)

        Args:
            testplan_id: ID of the test plan to run (required)
            description: Test run description (optional)
            notes: Test run notes (optional)

        Returns:
            Created test run data as dictionary (includes test_cases array)

        Raises:
            requests.HTTPError: If creation fails
        """
        data = {
            'testplan': testplan_id,
            'description': description,
            'notes': notes
        }

        response = self.post('testruns/', json=data)
        response.raise_for_status()
        return response.json()

    def list_testruns(self) -> List[Dict[str, Any]]:
        """
        Get list of all test runs.

        Returns:
            List of test run dictionaries

        Raises:
            requests.HTTPError: If request fails
        """
        response = self.get('testruns/')
        response.raise_for_status()
        return response.json()

    def get_testrun(self, testrun_id: int) -> Dict[str, Any]:
        """
        Get a specific test run by ID.

        Returns:
            Test run data including:
            - testplan_name
            - test_cases (array of TestRunCase objects with testcase_name, status, notes)

        Raises:
            requests.HTTPError: If test run not found or request fails
        """
        response = self.get(f'testruns/{testrun_id}/')
        response.raise_for_status()
        return response.json()

    def update_testrun(
        self,
        testrun_id: int,
        description: Optional[str] = None,
        status: Optional[str] = None,
        notes: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Update an existing test run (PATCH - partial update).

        Args:
            testrun_id: Test run ID
            description: New description (optional)
            status: New status: PENDING, RUNNING, PASSED, FAILED (optional)
            notes: New notes (optional)

        Returns:
            Updated test run data as dictionary

        Raises:
            requests.HTTPError: If update fails
        """
        data = {}
        if description is not None:
            data['description'] = description
        if status is not None:
            data['status'] = status
        if notes is not None:
            data['notes'] = notes

        response = self.patch(f'testruns/{testrun_id}/', json=data)
        response.raise_for_status()
        return response.json()

    def delete_testrun(self, testrun_id: int) -> bool:
        """
        Delete a test run.

        Note: This will also delete all associated TestRunCase instances (cascade).

        Args:
            testrun_id: Test run ID

        Returns:
            True if deletion was successful

        Raises:
            requests.HTTPError: If deletion fails
        """
        response = self.delete(f'testruns/{testrun_id}/')
        response.raise_for_status()
        return response.status_code == 204

    def testrun_exists(self, testrun_id: int) -> bool:
        """
        Check if a test run exists.

        Args:
            testrun_id: Test run ID

        Returns:
            True if test run exists, False otherwise
        """
        try:
            self.get_testrun(testrun_id)
            return True
        except:
            return False

    def get_testrun_cases(self, testrun_id: int) -> List[Dict[str, Any]]:
        """
        Get all test run cases for a specific test run.

        Args:
            testrun_id: Test run ID

        Returns:
            List of test run case dictionaries

        Raises:
            requests.HTTPError: If request fails
        """
        testrun = self.get_testrun(testrun_id)
        return testrun.get('test_cases', [])

    def update_testrun_case_status(
        self,
        testruncase_id: int,
        status: str,
        notes: str = ""
    ) -> Dict[str, Any]:
        """
        Update a test run case status.

        Args:
            testruncase_id: TestRunCase ID
            status: New status: PENDING, RUNNING, PASSED, FAILED
            notes: Optional notes

        Returns:
            Updated test run case data

        Raises:
            requests.HTTPError: If update fails
        """
        data = {
            'status': status
        }
        if notes:
            data['notes'] = notes

        response = self.patch(f'testruncases/{testruncase_id}/', json=data)
        response.raise_for_status()
        return response.json()

    def mark_testrun_case_passed(self, testruncase_id: int, notes: str = "") -> Dict[str, Any]:
        """
        Mark a test run case as PASSED.

        Args:
            testruncase_id: TestRunCase ID
            notes: Optional notes

        Returns:
            Updated test run case data
        """
        return self.update_testrun_case_status(testruncase_id, 'PASSED', notes)

    def mark_testrun_case_failed(self, testruncase_id: int, notes: str = "") -> Dict[str, Any]:
        """
        Mark a test run case as FAILED.

        Args:
            testruncase_id: TestRunCase ID
            notes: Optional notes (e.g., failure reason)

        Returns:
            Updated test run case data
        """
        return self.update_testrun_case_status(testruncase_id, 'FAILED', notes)

    def get_testrun_statistics(self, testrun_id: int) -> Dict[str, int]:
        """
        Get statistics for a test run (count of each status).

        Args:
            testrun_id: Test run ID

        Returns:
            Dictionary with counts: {
                'total': X,
                'PENDING': X,
                'RUNNING': X,
                'PASSED': X,
                'FAILED': X
            }
        """
        test_cases = self.get_testrun_cases(testrun_id)

        stats = {
            'total': len(test_cases),
            'PENDING': 0,
            'RUNNING': 0,
            'PASSED': 0,
            'FAILED': 0
        }

        for tc in test_cases:
            status = tc.get('status', 'PENDING')
            if status in stats:
                stats[status] += 1

        return stats