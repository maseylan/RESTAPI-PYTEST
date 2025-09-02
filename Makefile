# Makefile for API Test Framework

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
