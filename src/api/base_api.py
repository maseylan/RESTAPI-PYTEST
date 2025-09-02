"""Base API client class for REST API testing."""

import json
import logging
from typing import Dict, Optional, Any, Union
from urllib.parse import urljoin

import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry


class BaseAPI:
    """Base API client with common HTTP methods and configurations."""
    
    def __init__(
        self,
        base_url: str,
        headers: Optional[Dict[str, str]] = None,
        timeout: int = 30,
        verify_ssl: bool = True,
        retry_count: int = 3,
        backoff_factor: float = 0.3
    ):
        """Initialize Base API client."""
        self.base_url = base_url
        self.timeout = timeout
        self.verify_ssl = verify_ssl
        
        # Initialize session with retry strategy
        self.session = self._create_session(retry_count, backoff_factor)
        
        # Set default headers
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        if headers:
            self.headers.update(headers)
        
        self.session.headers.update(self.headers)
    
    def _create_session(self, retry_count: int, backoff_factor: float) -> requests.Session:
        """Create requests session with retry strategy."""
        session = requests.Session()
        
        retry_strategy = Retry(
            total=retry_count,
            backoff_factor=backoff_factor,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "PUT", "DELETE", "OPTIONS", "TRACE"]
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        return session
    
    def _build_url(self, endpoint: str) -> str:
        """Build complete URL from base URL and endpoint."""
        return urljoin(self.base_url, endpoint)
    
    def request(
        self,
        method: str,
        endpoint: str,
        **kwargs
    ) -> requests.Response:
        """Make HTTP request."""
        url = self._build_url(endpoint)
        
        response = self.session.request(
            method, 
            url, 
            timeout=self.timeout,
            verify=self.verify_ssl,
            **kwargs
        )
        
        return response
    
    def get(self, endpoint: str, **kwargs) -> requests.Response:
        """Make GET request."""
        return self.request('GET', endpoint, **kwargs)
    
    def post(self, endpoint: str, **kwargs) -> requests.Response:
        """Make POST request."""
        return self.request('POST', endpoint, **kwargs)
    
    def put(self, endpoint: str, **kwargs) -> requests.Response:
        """Make PUT request."""
        return self.request('PUT', endpoint, **kwargs)
    
    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        """Make DELETE request."""
        return self.request('DELETE', endpoint, **kwargs)
