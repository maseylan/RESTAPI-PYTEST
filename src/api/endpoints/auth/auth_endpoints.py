"""User endpoints for API testing."""

from typing import Dict, Any, Optional
from src.api.base_api import BaseAPI

class UserEndpoints:
    """User-related API endpoints."""

    def __init__(self, api_client: BaseAPI):
        """Initialize user endpoints."""
        self.api_client = api_client
        self.base_endpoint = "api/v8/auth/login"

    def valid_login(self, params: Optional[Dict[str, Any]]):
        "Valid Login Case"
        return self.api_client.post(
            self.base_endpoint,
            params=params,
        )

    def get_all_users(self, params: Optional[Dict[str, Any]] = None):
        """Get all users."""
        return self.api_client.get(self.base_endpoint, params=params)

    def get_user(self, user_id: int):
        """Get user by ID."""
        endpoint = f"{self.base_endpoint}/{user_id}"
        return self.api_client.get(endpoint)

    def create_user(self, user_data: Dict[str, Any]):
        """Create new user."""
        return self.api_client.post(self.base_endpoint, json=user_data)

    def update_user(self, user_id: int, user_data: Dict[str, Any]):
        """Update user."""
        endpoint = f"{self.base_endpoint}/{user_id}"
        return self.api_client.put(endpoint, json=user_data)

    def delete_user(self, user_id: int):
        """Delete user."""
        endpoint = f"{self.base_endpoint}/{user_id}"
        return self.api_client.delete(endpoint)
