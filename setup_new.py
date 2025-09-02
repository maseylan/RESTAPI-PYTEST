#!/usr/bin/env python3
"""
Complete API Test Framework Setup Script
Run this script to create the entire framework structure with all files.
Usage: python create_framework.py
"""

import os
import sys
import json
import yaml
import shutil
from pathlib import Path
from typing import Dict, Any


class CompleteFrameworkSetup:
    """Setup complete API test framework with all files."""
    
    def __init__(self, base_path: str = None):
        """Initialize setup."""
        if base_path:
            self.root_dir = Path(base_path)
        else:
            self.root_dir = Path.cwd() / "api-test-framework"
        
        self.config_dir = self.root_dir / "config"
        self.reports_dir = self.root_dir / "reports"
        self.src_dir = self.root_dir / "src"
        self.tests_dir = self.root_dir / "tests"
        self.scripts_dir = self.root_dir / "scripts"
        self.requirements_dir = self.root_dir / "requirements"
    
    def create_all_directories(self):
        """Create all necessary directories."""
        directories = [
            # Config directories
            self.config_dir / "environments",
            self.config_dir / "test_data",
            
            # Reports directories
            self.reports_dir / "html",
            self.reports_dir / "allure-results",
            self.reports_dir / "logs",
            self.reports_dir / "coverage",
            
            # Source directories
            self.src_dir / "api" / "endpoints",
            self.src_dir / "models",
            self.src_dir / "utils",
            self.src_dir / "constants",
            
            # Test directories
            self.tests_dir / "api",
            self.tests_dir / "integration",
            self.tests_dir / "performance",
            
            # Other directories
            self.scripts_dir,
            self.requirements_dir,
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            print(f"✓ Created directory: {directory}")
            
            # Create __init__.py files in Python packages
            if any(part in str(directory) for part in ["src", "tests", "api", "models", "utils", "constants", "endpoints"]):
                init_file = directory / "__init__.py"
                if not init_file.exists():
                    init_file.write_text('"""Package initialization."""\n')
    
    def create_base_api_files(self):
        """Create base API implementation files."""
        
        # base_api.py
        base_api_content = '''"""Base API client class for REST API testing."""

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
            method_whitelist=["HEAD", "GET", "PUT", "DELETE", "OPTIONS", "TRACE"]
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
'''
        
        file_path = self.src_dir / "api" / "base_api.py"
        file_path.write_text(base_api_content)
        print(f"✓ Created: {file_path}")
        
        # user_endpoints.py
        user_endpoints_content = '''"""User endpoints for API testing."""

from typing import Dict, Any, Optional
from src.api.base_api import BaseAPI


class UserEndpoints:
    """User-related API endpoints."""
    
    def __init__(self, api_client: BaseAPI):
        """Initialize user endpoints."""
        self.api_client = api_client
        self.base_endpoint = "/users"
    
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
'''
        
        file_path = self.src_dir / "api" / "endpoints" / "user_endpoints.py"
        file_path.write_text(user_endpoints_content)
        print(f"✓ Created: {file_path}")
    
    def create_test_files(self):
        """Create test files."""
        
        # conftest.py
        conftest_content = '''"""Pytest configuration and fixtures."""

import pytest
import yaml
from pathlib import Path
from src.api.base_api import BaseAPI


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Environment to run tests against: dev, staging, or prod"
    )


@pytest.fixture(scope="session")
def environment(request):
    """Get test environment."""
    return request.config.getoption("--env")


@pytest.fixture(scope="session")
def config_data(environment):
    """Load configuration data based on environment."""
    config_path = Path(__file__).parent.parent / "config" / "environments" / f"{environment}.yaml"
    
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    
    return config


@pytest.fixture(scope="session")
def api_client(config_data):
    """Create API client instance."""
    client = BaseAPI(
        base_url=config_data.get("base_url"),
        headers=config_data.get("headers", {}),
        timeout=config_data.get("timeout", 30),
        verify_ssl=config_data.get("verify_ssl", True)
    )
    
    yield client
'''
        
        file_path = self.tests_dir / "conftest.py"
        file_path.write_text(conftest_content)
        print(f"✓ Created: {file_path}")
        
        # test_users.py
        test_users_content = '''"""User API endpoint tests."""

import pytest
from src.api.endpoints.user_endpoints import UserEndpoints


class TestUserAPI:
    """Test cases for User API endpoints."""
    
    @pytest.mark.smoke
    def test_get_all_users(self, api_client):
        """Test GET /users endpoint."""
        user_api = UserEndpoints(api_client)
        response = user_api.get_all_users()
        
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    @pytest.mark.regression
    def test_get_user_by_id(self, api_client):
        """Test GET /users/{id} endpoint."""
        user_api = UserEndpoints(api_client)
        response = user_api.get_user(1)
        
        assert response.status_code == 200
        assert response.json()["id"] == 1
    
    @pytest.mark.smoke
    def test_create_user(self, api_client):
        """Test POST /users endpoint."""
        user_api = UserEndpoints(api_client)
        user_data = {
            "name": "Test User",
            "email": "test@example.com"
        }
        
        response = user_api.create_user(user_data)
        assert response.status_code in [200, 201]
'''
        
        file_path = self.tests_dir / "api" / "test_users.py"
        file_path.write_text(test_users_content)
        print(f"✓ Created: {file_path}")
    
    def create_config_files(self):
        """Create configuration files."""
        
        # Environment configs
        environments = {
            "dev": {
                "base_url": "https://jsonplaceholder.typicode.com",
                "timeout": 30,
                "verify_ssl": False,
                "headers": {
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                }
            },
            "staging": {
                "base_url": "https://staging-api.example.com",
                "timeout": 30,
                "verify_ssl": True,
                "headers": {
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                }
            },
            "prod": {
                "base_url": "https://api.example.com",
                "timeout": 20,
                "verify_ssl": True,
                "headers": {
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                }
            }
        }
        
        for env_name, config in environments.items():
            file_path = self.config_dir / "environments" / f"{env_name}.yaml"
            with open(file_path, 'w') as f:
                yaml.dump(config, f, default_flow_style=False)
            print(f"✓ Created: {file_path}")
        
        # Test data files
        users_data = {
            "valid_user": {
                "username": "testuser",
                "email": "test@example.com",
                "password": "Test@123"
            }
        }
        
        file_path = self.config_dir / "test_data" / "users.json"
        with open(file_path, 'w') as f:
            json.dump(users_data, f, indent=2)
        print(f"✓ Created: {file_path}")
    
    def create_requirements_files(self):
        """Create requirements files."""
        
        base_requirements = """pytest==7.4.3
pytest-html==4.1.1
pytest-cov==4.1.0
pytest-xdist==3.5.0
requests==2.31.0
pyyaml==6.0.1
jsonschema==4.20.0
faker==22.0.0
python-dotenv==1.0.0
allure-pytest==2.13.2
"""
        
        file_path = self.requirements_dir / "base.txt"
        file_path.write_text(base_requirements)
        print(f"✓ Created: {file_path}")
        
        dev_requirements = """-r base.txt
black==23.12.1
flake8==7.0.0
mypy==1.8.0
pre-commit==3.6.0
"""
        
        file_path = self.requirements_dir / "dev.txt"
        file_path.write_text(dev_requirements)
        print(f"✓ Created: {file_path}")
    
    def create_pytest_ini(self):
        """Create pytest.ini file."""
        
        pytest_ini_content = """[pytest]
minversion = 6.0
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
pythonpath = .

addopts = 
    -v
    --strict-markers
    --tb=short

markers =
    smoke: Smoke tests
    regression: Regression tests
    slow: Slow tests
"""
        
        file_path = self.root_dir / "pytest.ini"
        file_path.write_text(pytest_ini_content)
        print(f"✓ Created: {file_path}")
    
    def create_readme(self):
        """Create README.md file."""
        
        readme_content = """# API Test Framework

A comprehensive REST API testing framework built with pytest.

## 🚀 Quick Start

### Installation

1. Install dependencies:
```bash
pip install -r requirements/base.txt
```

2. Run tests:
```bash
# All tests
pytest

# Smoke tests only
pytest -m smoke

# Specific environment
pytest --env=staging
```

## 📁 Project Structure

```
api-test-framework/
├── config/
│   ├── environments/      # Environment configs
│   └── test_data/         # Test data files
├── src/
│   ├── api/              # API client classes
│   ├── models/           # Data models
│   └── utils/            # Utilities
├── tests/
│   ├── api/              # API tests
│   ├── integration/      # Integration tests
│   └── performance/      # Performance tests
├── reports/              # Test reports
├── requirements/         # Dependencies
└── pytest.ini           # Pytest configuration
```

## 🧪 Running Tests

```bash
# Run all tests
pytest

# Run with HTML report
pytest --html=reports/html/report.html

# Run with coverage
pytest --cov=src --cov-report=html
```

## 📊 Test Markers

- `@pytest.mark.smoke` - Quick validation tests
- `@pytest.mark.regression` - Full regression suite
- `@pytest.mark.slow` - Long-running tests

## 🔧 Configuration

Edit `config/environments/{env}.yaml` to configure different environments.

## 📝 License

MIT License
"""
        
        file_path = self.root_dir / "README.md"
        file_path.write_text(readme_content)
        print(f"✓ Created: {file_path}")
    
    def create_gitignore(self):
        """Create .gitignore file."""
        
        gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
.venv

# Testing
.pytest_cache/
.coverage
htmlcov/
*.cover
.hypothesis/

# Reports
reports/html/*
reports/allure-results/*
reports/logs/*
reports/coverage/*

# IDE
.idea/
.vscode/
*.swp
*.swo

# Environment
.env
*.log

# OS
.DS_Store
Thumbs.db
"""
        
        file_path = self.root_dir / ".gitignore"
        file_path.write_text(gitignore_content)
        print(f"✓ Created: {file_path}")
    
    def create_env_example(self):
        """Create .env.example file."""
        
        env_content = """# API Configuration
BASE_URL=https://api.example.com
API_KEY=your-api-key-here

# Test Configuration
TEST_TIMEOUT=30
ENVIRONMENT=dev
"""
        
        file_path = self.root_dir / ".env.example"
        file_path.write_text(env_content)
        print(f"✓ Created: {file_path}")
    
    def create_makefile(self):
        """Create Makefile."""
        
        makefile_content = """# Makefile for API Test Framework

.PHONY: help install test clean

help:
	@echo "Available commands:"
	@echo "  make install    - Install dependencies"
	@echo "  make test       - Run all tests"
	@echo "  make test-smoke - Run smoke tests"
	@echo "  make clean      - Clean generated files"

install:
	pip install -r requirements/base.txt

test:
	pytest -v

test-smoke:
	pytest -v -m smoke

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache
	rm -rf reports/html/*
	rm -rf reports/logs/*
"""
        
        file_path = self.root_dir / "Makefile"
        file_path.write_text(makefile_content)
        print(f"✓ Created: {file_path}")
    
    def run(self):
        """Run the complete setup process."""
        print("=" * 60)
        print("🚀 Creating API Test Framework")
        print("=" * 60)
        
        print(f"\n📁 Creating framework in: {self.root_dir}\n")
        
        # Create all components
        print("1. Creating directories...")
        self.create_all_directories()
        
        print("\n2. Creating API implementation files...")
        self.create_base_api_files()
        
        print("\n3. Creating test files...")
        self.create_test_files()
        
        print("\n4. Creating configuration files...")
        self.create_config_files()
        
        print("\n5. Creating requirements files...")
        self.create_requirements_files()
        
        print("\n6. Creating pytest configuration...")
        self.create_pytest_ini()
        
        # print("\n7. Creating documentation...")
        # self.create_readme()
        
        print("\n8. Creating additional files...")
        self.create_gitignore()
        self.create_env_example()
        self.create_makefile()
        
        print("\n" + "=" * 60)
        print("✅ Framework created successfully!")
        print("=" * 60)
        
        print("\n📋 Next steps:")
        print(f"1. cd {self.root_dir}")
        print("2. pip install -r requirements/base.txt")
        print("3. pytest -v")
        print("\n🎉 Happy Testing!")


if __name__ == "__main__":
    # You can specify a custom path or use current directory
    # setup = CompleteFrameworkSetup("/path/to/your/project")
    setup = CompleteFrameworkSetup("D:/share/backup rafli/backup rafli/Custom Project/Pytest-RestAPI")  # Creates in current directory/api-test-framework
    setup.run()