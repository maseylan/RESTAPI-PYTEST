"""Setup configuration for API Test Framework."""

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
        "python-dotenv>=1.0.0",
    ],
    extras_require={
        "dev": [
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
            "pre-commit>=3.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "api-test=scripts.run_tests:main",
        ],
    },
)