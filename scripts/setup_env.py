"""Environment setup script for the API test framework."""

import os
import sys
import json
# import yaml
import shutil
from pathlib import Path
from typing import Dict, Any


class EnvironmentSetup:
    """Setup test environment and configuration."""
    
    def __init__(self):
        """Initialize setup."""
        self.root_dir = Path(__file__).parent
        self.config_dir = self.root_dir / "config"
        self.reports_dir = self.root_dir / "reports"
        
    def create_directories(self):
        """Create necessary directories."""
        directories = [
            self.config_dir / "environments",
            self.config_dir / "test_data",
            self.reports_dir / "html",
            self.reports_dir / "allure-results",
            self.reports_dir / "logs",
            self.reports_dir / "coverage",
            self.root_dir / "src" / "api" / "endpoints",
            self.root_dir / "src" / "models",
            self.root_dir / "src" / "utils",
            self.root_dir / "src" / "constants",
            self.root_dir / "tests" / "api",
            self.root_dir / "tests" / "integration",
            self.root_dir / "tests" / "performance",
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            print(f"✓ Created directory: {directory}")
            
            # Create __init__.py files in Python packages
            if directory.parent.name in ["src", "tests"] or directory.name in ["api", "models", "utils", "constants", "endpoints"]:
                init_file = directory / "__init__.py"
                if not init_file.exists():
                    init_file.write_text("")
                    print(f"  Created __init__.py in {directory}")
    
    def create_environment_configs(self):
        """Create environment configuration files."""
        environments = {
            "dev": {
                "base_url": "https://jsonplaceholder.typicode.com",
                "timeout": 30,
                "verify_ssl": False,
                "headers": {
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                },
                "retry_count": 3,
                "backoff_factor": 0.3
            },
            "staging": {
                "base_url": "https://staging-api.example.com",
                "timeout": 30,
                "verify_ssl": True,
                "headers": {
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                },
                "retry_count": 3,
                "backoff_factor": 0.3
            },
            "prod": {
                "base_url": "https://api.example.com",
                "timeout": 20,
                "verify_ssl": True,
                "headers": {
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                },
                "retry_count": 2,
                "backoff_factor": 0.5
            }
        }
        
        for env_name, config in environments.items():
            file_path = self.config_dir / "environments" / f"{env_name}.yaml"
            if not file_path.exists():
                with open(file_path, 'w') as f:
                    yaml.dump(config, f, default_flow_style=False)
                print(f"✓ Created environment config: {file_path}")
    
    def create_test_data_files(self):
        """Create sample test data files."""
        test_data = {
            "users.json": {
                "valid_user": {
                    "username": "testuser",
                    "email": "test@example.com",
                    "password": "Test@123",
                    "first_name": "Test",
                    "last_name": "User"
                },
                "admin_user": {
                    "username": "adminuser",
                    "email": "admin@example.com",
                    "password": "Admin@123",
                    "first_name": "Admin",
                    "last_name": "User",
                    "role": "admin"
                },
                "invalid_users": [
                    {"username": "", "email": "test@test.com", "password": "pass"},
                    {"username": "test", "email": "invalid", "password": "Test@123"},
                    {"username": "test", "email": "test@test.com", "password": ""}
                ]
            },
            "products.json": {
                "valid_product": {
                    "name": "Test Product",
                    "description": "This is a test product",
                    "price": 99.99,
                    "category": "Electronics",
                    "stock": 100
                },
                "products_list": [
                    {
                        "name": "Product 1",
                        "price": 49.99,
                        "category": "Books"
                    },
                    {
                        "name": "Product 2",
                        "price": 149.99,
                        "category": "Electronics"
                    }
                ]
            }
        }
        
        for filename, data in test_data.items():
            file_path = self.config_dir / "test_data" / filename
            if not file_path.exists():
                with open(file_path, 'w') as f:
                    json.dump(data, f, indent=2)
                print(f"✓ Created test data file: {file_path}")
    
    def create_env_file(self):
        """Create .env file from template."""
        env_template = self.root_dir / ".env.example"
        env_file = self.root_dir / ".env"
        
        if not env_file.exists() and env_template.exists():
            shutil.copy(env_template, env_file)
            print(f"✓ Created .env file from template")
    
    def create_setup_py(self):
        """Create setup.py file."""
        setup_content = '''"""Setup configuration for API Test Framework."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="api-test-framework",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A comprehensive REST API testing framework",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/api-test-framework",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pytest>=7.0.0",
        "requests>=2.28.0",
        "pyyaml>=6.0",
        "faker>=18.0.0",
        "jsonschema>=4.0.0",
        "allure-pytest>=2.13.0",
    ],
)
'''
        
        setup_file = self.root_dir / "setup.py"
        if not setup_file.exists():
            setup_file.write_text(setup_content)
            print(f"✓ Created setup.py file")
    
    def create_pre_commit_config(self):
        """Create pre-commit configuration."""
        pre_commit_content = """repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-json
      - id: check-merge-conflict
      - id: check-ast
      - id: debug-statements

  - repo: https://github.com/psf/black
    rev: 23.12.1
    hooks:
      - id: black
        language_version: python3

  - repo: https://github.com/PyCQA/flake8
    rev: 7.0.0
    hooks:
      - id: flake8
        args: ['--max-line-length=120', '--ignore=E203,W503']

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.8.0
    hooks:
      - id: mypy
        additional_dependencies: [types-requests, types-PyYAML]
"""
        
        pre_commit_file = self.root_dir / ".pre-commit-config.yaml"
        if not pre_commit_file.exists():
            pre_commit_file.write_text(pre_commit_content)
            print(f"✓ Created .pre-commit-config.yaml file")
    
    def verify_installation(self):
        """Verify Python packages are installed."""
        required_packages = [
            "pytest",
            "requests",
            "pyyaml",
            "faker",
            "jsonschema"
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package)
                print(f"✓ {package} is installed")
            except ImportError:
                missing_packages.append(package)
                print(f"✗ {package} is not installed")
        
        if missing_packages:
            print(f"\n⚠ Missing packages: {', '.join(missing_packages)}")
            print("Please run: pip install -r requirements/base.txt")
            return False
        return True
    
    def run(self):
        """Run the setup process."""
        print("=" * 50)
        print("API Test Framework - Environment Setup")
        print("=" * 50)
        
        print("\n1. Creating directories...")
        self.create_directories()
        
        print("\n2. Creating environment configurations...")
        self.create_environment_configs()
        
        print("\n3. Creating test data files...")
        self.create_test_data_files()
        
        print("\n4. Creating environment file...")
        self.create_env_file()
        
        print("\n5. Creating setup.py...")
        self.create_setup_py()
        
        print("\n6. Creating pre-commit configuration...")
        self.create_pre_commit_config()
        
        print("\n7. Verifying installations...")
        installation_ok = self.verify_installation()
        
        print("\n" + "=" * 50)
        if installation_ok:
            print("✓ Setup completed successfully!")
            print("\nNext steps:")
            print("1. Update .env file with your API credentials")
            print("2. Update config/environments/*.yaml with your API endpoints")
            print("3. Run tests with: pytest or make test")
        else:
            print("⚠ Setup completed with warnings")
            print("Please install missing packages before running tests")
        print("=" * 50)


if __name__ == "__main__":
    setup = EnvironmentSetup()
    setup.run()
