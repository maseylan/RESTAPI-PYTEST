"""Pytest configuration and fixtures."""

import pytest
import yaml
from pathlib import Path
from src.api.base_api import BaseAPI

from src.utils.logger import get_logger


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


@pytest.fixture
def logger():
    """Provide logger fixture for individual tests."""
    return get_logger("test", level="INFO")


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
