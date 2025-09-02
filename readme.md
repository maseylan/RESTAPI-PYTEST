# REST API Testing Framework

## 📋 Overview

A comprehensive, modular REST API testing framework built with pytest, designed for scalability, maintainability, and ease of use. This framework supports multiple environments, detailed reporting, and follows best practices for API automation testing.

## 🏗️ Project Structure

```
api-test-framework/
│
├── config/
│   ├── __init__.py
│   ├── config.yaml               # Main configuration file
│   ├── environments/
│   │   ├── dev.yaml              # Development environment config
│   │   ├── staging.yaml          # Staging environment config
│   │   └── prod.yaml             # Production environment config
│   └── test_data/
│       ├── users.json            # Test data for user endpoints
│       └── products.json         # Test data for product endpoints
│
├── src/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── base_api.py          # Base API client class
│   │   ├── endpoints/
│   │   │   ├── __init__.py
│   │   │   ├── auth_endpoints.py
│   │   │   ├── user_endpoints.py
│   │   │   └── product_endpoints.py
│   │   └── request_manager.py   # HTTP request wrapper
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py              # User data model
│   │   ├── product.py           # Product data model
│   │   └── response.py          # API response model
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py            # Logging utility
│   │   ├── data_generator.py    # Test data generation
│   │   ├── validators.py        # Response validators
│   │   ├── file_helper.py       # File operations
│   │   └── db_helper.py         # Database utilities
│   │
│   └── constants/
│       ├── __init__.py
│       ├── status_codes.py      # HTTP status codes
│       └── endpoints.py         # API endpoint constants
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Pytest fixtures and hooks
│   ├── test_base.py             # Base test class
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── test_authentication.py
│   │   ├── test_users.py
│   │   ├── test_products.py
│   │   └── test_orders.py
│   │
│   ├── integration/
│   │   ├── __init__.py
│   │   ├── test_user_workflow.py
│   │   └── test_order_workflow.py
│   │
│   └── performance/
│       ├── __init__.py
│       └── test_load.py         # Performance tests
│
├── reports/
│   ├── html/                    # HTML test reports
│   ├── allure-results/          # Allure report data
│   └── logs/                    # Test execution logs
│
├── scripts/
│   ├── run_tests.sh             # Shell script for Unix/Mac
│   ├── run_tests.bat            # Batch script for Windows
│   └── setup_env.py             # Environment setup script
│
├── requirements/
│   ├── base.txt                 # Base requirements
│   ├── dev.txt                  # Development requirements
│   └── prod.txt                 # Production requirements
│
├── .env.example                 # Environment variables template
├── .gitignore
├── pytest.ini                   # Pytest configuration
├── setup.py                     # Package setup file
├── Dockerfile                   # Docker configuration
├── docker-compose.yml           # Docker compose configuration
├── Makefile                     # Makefile for common tasks
└── README.md                    # This file

```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/api-test-framework.git
cd api-test-framework
```

2. **Create virtual environment**
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On Unix/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements/base.txt

# For development
pip install -r requirements/dev.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env file with your configuration
```

5. **Run setup script**
```bash
python scripts/setup_env.py
```

## 📝 Configuration

### Environment Configuration

Edit `config/environments/{env}.yaml` files:

```yaml
# config/environments/dev.yaml
base_url: https://api-dev.example.com
timeout: 30
verify_ssl: false
headers:
  Content-Type: application/json
  Accept: application/json
```

### Test Data Configuration

Store test data in `config/test_data/` directory:

```json
// config/test_data/users.json
{
  "valid_user": {
    "username": "testuser",
    "email": "test@example.com",
    "password": "Test@123"
  }
}
```

## 🧪 Running Tests

### Run all tests
```bash
pytest
```

### Run specific test file
```bash
pytest tests/api/test_users.py
```

### Run tests by marker
```bash
# Run only smoke tests
pytest -m smoke

# Run only critical tests
pytest -m critical
```

### Run tests for specific environment
```bash
pytest --env=staging
```

### Run with specific options
```bash
# Verbose output with coverage
pytest -v --cov=src --cov-report=html

# Parallel execution
pytest -n 4

# Generate Allure report
pytest --alluredir=reports/allure-results
```

### Using Makefile
```bash
# Run all tests
make test

# Run smoke tests
make test-smoke

# Generate reports
make report

# Clean up
make clean
```

## 📊 Test Reports

### HTML Reports
```bash
pytest --html=reports/html/report.html --self-contained-html
```

### Allure Reports
```bash
# Generate Allure results
pytest --alluredir=reports/allure-results

# Serve Allure report
allure serve reports/allure-results
```

### Coverage Reports
```bash
pytest --cov=src --cov-report=html --cov-report=term
```

## 🏷️ Test Markers

The framework uses pytest markers to categorize tests:

- `@pytest.mark.smoke` - Quick validation tests
- `@pytest.mark.regression` - Full regression suite
- `@pytest.mark.critical` - Critical functionality tests
- `@pytest.mark.slow` - Long-running tests
- `@pytest.mark.skip` - Skip test
- `@pytest.mark.parametrize` - Data-driven tests

## 📦 Key Features

### 1. Modular Architecture
- Separation of concerns (API clients, models, utilities)
- Reusable components
- Easy to extend and maintain

### 2. Multiple Environment Support
- Development, Staging, Production configurations
- Environment-specific test data
- Easy environment switching

### 3. Comprehensive Logging
- Detailed request/response logging
- Error tracking
- Performance metrics

### 4. Data-Driven Testing
- Support for JSON/YAML test data
- Parameterized tests
- Dynamic test data generation

### 5. Reporting
- HTML reports
- Allure integration
- Coverage reports
- Custom report generation

### 6. CI/CD Ready
- Docker support
- Jenkins/GitHub Actions integration
- Parallel execution support

## 🐳 Docker Support

### Build Docker image
```bash
docker build -t api-test-framework .
```

### Run tests in Docker
```bash
docker run api-test-framework pytest -v
```

### Using Docker Compose
```bash
docker-compose up --build
```

## 🔄 CI/CD Integration

### GitHub Actions Example
```yaml
name: API Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    - name: Install dependencies
      run: |
        pip install -r requirements/base.txt
    - name: Run tests
      run: |
        pytest --cov=src --cov-report=xml
    - name: Upload coverage
      uses: codecov/codecov-action@v1
```

### Jenkins Pipeline Example
```groovy
pipeline {
    agent any
    stages {
        stage('Setup') {
            steps {
                sh 'pip install -r requirements/base.txt'
            }
        }
        stage('Test') {
            steps {
                sh 'pytest --junitxml=reports/junit.xml'
            }
        }
        stage('Report') {
            steps {
                junit 'reports/junit.xml'
            }
        }
    }
}
```

## 📖 Writing Tests

### Basic Test Example
```python
# tests/api/test_users.py
import pytest
from src.api.endpoints.user_endpoints import UserEndpoints

class TestUsers:
    
    @pytest.mark.smoke
    def test_get_user(self, api_client):
        user_api = UserEndpoints(api_client)
        response = user_api.get_user(user_id=1)
        
        assert response.status_code == 200
        assert response.json()['id'] == 1
    
    @pytest.mark.parametrize("user_id", [1, 2, 3])
    def test_multiple_users(self, api_client, user_id):
        user_api = UserEndpoints(api_client)
        response = user_api.get_user(user_id=user_id)
        
        assert response.status_code == 200
```

### Using Fixtures
```python
# tests/conftest.py
import pytest
from src.api.base_api import BaseAPI

@pytest.fixture(scope="session")
def api_client():
    return BaseAPI()

@pytest.fixture
def auth_token(api_client):
    # Logic to get auth token
    return "your-auth-token"
```

## 🛠️ Development

### Code Style
- Follow PEP 8 guidelines
- Use type hints
- Write docstrings for all functions
- Maximum line length: 120 characters

### Pre-commit Hooks
```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

### Running Linters
```bash
# Run flake8
flake8 src tests

# Run black
black src tests

# Run mypy
mypy src
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📚 Best Practices

1. **Keep tests independent** - Each test should be able to run in isolation
2. **Use fixtures** - Leverage pytest fixtures for setup and teardown
3. **Implement proper waits** - Use explicit waits instead of sleep
4. **Log everything** - Comprehensive logging helps debugging
5. **Clean test data** - Clean up test data after test execution
6. **Version control test data** - Keep test data in version control
7. **Document tests** - Write clear test descriptions
8. **Review regularly** - Regular code reviews improve quality

## 🐛 Troubleshooting

### Common Issues

1. **SSL Certificate Errors**
   - Set `verify_ssl: false` in environment config for dev/staging
   
2. **Connection Timeouts**
   - Increase timeout in configuration
   - Check network connectivity
   
3. **Authentication Failures**
   - Verify credentials in .env file
   - Check token expiration

4. **Import Errors**
   - Ensure virtual environment is activated
   - Run `pip install -e .` to install package in editable mode

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Team

- **Your Name** - *Initial work* - [YourGitHub](https://github.com/yourusername)

## 🙏 Acknowledgments

- pytest documentation
- Requests library
- Allure Framework
- Community contributors

## 📧 Contact

For questions or support, please contact: your-email@example.com

---

**Happy Testing! 🚀**