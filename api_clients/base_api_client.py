import requests
from typing import Optional, Dict, Any


class BaseAPIClient:
    """
    Base API client with common HTTP methods and JWT token management.

    All API clients should inherit from this class.
    """

    def __init__(self, base_url: str):
        """
        Initialize base API client.

        Args:
            base_url: Base URL for API (e.g., http://localhost:8000/api)
        """
        self.base_url = base_url.rstrip('/')  # Remove trailing slash
        self.session = requests.Session()
        self.jwt_token: Optional[str] = None

    def set_jwt_token(self, token: str):
        """
        Set JWT token for authentication.

        Args:
            token: JWT access token
        """
        self.jwt_token = token
        self.session.headers.update({
            'Authorization': f'Bearer {token}'
        })

    def clear_jwt_token(self):
        """Clear JWT token from session."""
        self.jwt_token = None
        if 'Authorization' in self.session.headers:
            del self.session.headers['Authorization']

    def _build_url(self, endpoint: str) -> str:
        """
        Build full URL from endpoint.

        Args:
            endpoint: API endpoint (e.g., 'features/' or '/features/')

        Returns:
            Full URL
        """
        endpoint = endpoint.lstrip('/')
        return f"{self.base_url}/{endpoint}"

    def get(self, endpoint: str, **kwargs) -> requests.Response:
        """
        Send GET request.

        Args:
            endpoint: API endpoint
            **kwargs: Additional arguments for requests.get()

        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        response = self.session.get(url, **kwargs)
        return response

    def post(self, endpoint: str, **kwargs) -> requests.Response:
        """
        Send POST request.

        Args:
            endpoint: API endpoint
            **kwargs: Additional arguments for requests.post()

        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        response = self.session.post(url, **kwargs)
        return response

    def put(self, endpoint: str, **kwargs) -> requests.Response:
        """
        Send PUT request.

        Args:
            endpoint: API endpoint
            **kwargs: Additional arguments for requests.put()

        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        response = self.session.put(url, **kwargs)
        return response

    def patch(self, endpoint: str, **kwargs) -> requests.Response:
        """
        Send PATCH request.

        Args:
            endpoint: API endpoint
            **kwargs: Additional arguments for requests.patch()

        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        response = self.session.patch(url, **kwargs)
        return response

    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        """
        Send DELETE request.

        Args:
            endpoint: API endpoint
            **kwargs: Additional arguments for requests.delete()

        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        response = self.session.delete(url, **kwargs)
        return response