"""User API endpoint tests."""

import json
import pytest
from src.api.base_api import BaseAPI
from src.api.endpoints.auth.auth_endpoints import UserEndpoints
import os
from requests.exceptions import JSONDecodeError
from src.utils.logger import get_logger

logger = get_logger(__name__, level="INFO")

try:
    with open(os.path.join("config", "test_data", "users.json"), "r") as f:
        users = json.load(f)
except FileNotFoundError:
    users = {}
    
class TestUserAPI:
    """Test cases for User API endpoints."""
    
    @pytest.mark.auth
    @pytest.mark.positive
    def test_valid_login(self, api_client: BaseAPI):
        """Test Post /auth/login"""
        user_api = UserEndpoints(api_client)
        response = user_api.valid_login(params=users)
        logger.info(users)
        try:
            response_data = response.json()
            logger.info(f"Parsed JSON: {response_data}")
            
            # Your original assertions
            assert response.status_code == 200
            assert isinstance(response_data, list)
        
        except JSONDecodeError:
            logger.info("Response is not valid JSON")
            logger.info(f"Response text: '{response.text}'")
        
        # Handle non-JSON responses
        if response.status_code == 200:
            # Maybe it's a plain text response
            response_message = response.text
            logger.info(f"Plain text response: {response_message}")
            
            # Adjust your assertions for non-JSON response
            assert response.status_code == 200
            assert response_message  # Just check it's not empty
        else:
            # Handle error responses
            assert False, f"Request failed with status {response.status_code}: {response.text}"
            
    @pytest.mark.auth
    @pytest.mark.negative
    def test_invalid_credentials_login(self, api_client: BaseAPI):
        """Test login with invalid credentials should fail"""
        
        logger.info(" NEGATIVE TEST: Invalid Credentials")
        logger.info("=" * 50)
        
        user_api = UserEndpoints(api_client)
        logger.info(f"Test data (invalid): {users}")
        
        response = user_api.valid_login(params=users)
        
        logger.info(f"Response status: {response.status_code}")
        logger.info(f"Response content: {response.text[:200]}...")
        
        # Negative test assertions - should fail
        assert response.status_code in [400, 401, 403, 422], f"Expected 4xx error, got {response.status_code}"
        
        try:
            response_data = response.json()
            logger.info(f"Error response JSON: {response_data}")
            
            # Should contain error information
            if isinstance(response_data, dict):
                error_indicators = ['error', 'message', 'detail', 'errors']
                has_error = any(key in response_data for key in error_indicators)
                assert has_error, f"Error response should contain error information: {list(response_data.keys())}"
            
        except JSONDecodeError:
            logger.info("Non-JSON error response received")
            # For HTML error pages, just check status code
            assert response.status_code != 200, "Should not return 200 for invalid credentials"
        
        logger.info("Invalid credentials test PASSED (correctly rejected)")
            
        response_data = response.json()
        print(response_data)
        assert response.status_code == 401
        # assert isinstance(response.json(), list)
    
    # @pytest.mark.regression
    # def test_get_user_by_id(self, api_client):
    #     """Test GET /users/{id} endpoint."""
    #     user_api = UserEndpoints(api_client)
    #     response = user_api.get_user(1)
        
    #     assert response.status_code == 200
    #     assert response.json()["id"] == 1
    
    # @pytest.mark.smoke
    # def test_create_user(self, api_client):
    #     """Test POST /users endpoint."""
    #     user_api = UserEndpoints(api_client)
    #     user_data = {
    #         "name": "Test User",
    #         "email": "test@example.com"
    #     }
        
    #     response = user_api.create_user(user_data)
    #     assert response.status_code in [200, 201]
