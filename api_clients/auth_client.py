from typing import Dict
from api_clients.base_api_client import BaseAPIClient


class AuthClient(BaseAPIClient):
    """
    Authentication API client for JWT token operations.
    """

    def get_jwt_tokens(self, username: str, password: str) -> Dict[str, str]:
        """
        Get JWT access and refresh tokens.

        Args:
            username: User's username
            password: User's password

        Returns:
            Dictionary with 'access' and 'refresh' tokens

        Raises:
            requests.HTTPError: If authentication fails
        """
        response = self.post(
            'token/',
            json={
                'username': username,
                'password': password
            }
        )
        response.raise_for_status()
        return response.json()

    def refresh_access_token(self, refresh_token: str) -> Dict[str, str]:
        """
        Refresh access token using refresh token.

        Args:
            refresh_token: JWT refresh token

        Returns:
            Dictionary with new 'access' token

        Raises:
            requests.HTTPError: If refresh fails
        """
        response = self.post(
            'token/refresh/',
            json={
                'refresh': refresh_token
            }
        )
        response.raise_for_status()
        return response.json()

    def authenticate(self, username: str, password: str) -> str:
        """
        Authenticate and return access token.

        Convenience method that gets tokens and returns only the access token.

        Args:
            username: User's username
            password: User's password

        Returns:
            JWT access token string

        Raises:
            requests.HTTPError: If authentication fails
        """
        tokens = self.get_jwt_tokens(username, password)
        return tokens['access']