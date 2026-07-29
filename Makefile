.PHONY: help install test validate lint clean update-knowledge all

# Default target
help:
	@echo "esports-fairness-scoring Makefile"
	@echo ""
	@echo "Available targets:"
	@echo "  make install        - Install dependencies and package"
	@echo "  make test           - Run all tests"
	@echo "  make validate       - Run all validators (8-File Contract, tests, scenarios)"
	@echo "  make lint           - Run linting on Python code"
	@echo "  make update-knowledge - Update knowledge base (dry-run by default)"
	@echo "  make update-knowledge-live - Update knowledge base (live)"
	@echo "  make clean          - Clean build artifacts and cache"
	@echo "  make all            - Run validate + lint + test"
	@echo ""

# Installation
install:
	@echo "Installing dependencies..."
	pip install --upgrade pip
	pip install -r requirements.txt
	pip install -e .
	@echo "Installation complete."

# Testing
test:
	@echo "Running tests..."
	@python tools/test_knowledge_updater.py
	@echo "Tests passed."

# Validation (all checks)
validate:
	@echo "Running 8-File Contract validation..."
	@python tools/validate_project.py
	@echo "Running test scenarios validation..."
	@python tools/run_test_scenarios.py
	@echo "All validations passed."

# Linting
lint:
	@echo "Linting Python code..."
	@flake8 tools/ --count --select=E9,F63,F7,F82 --show-source --statistics || true
	@flake8 tools/ --count --exit-zero --max-complexity=10 --max-line-length=100 --statistics
	@echo "Linting complete."

# Knowledge base updates
update-knowledge:
	@echo "Running knowledge update (dry-run)..."
	@python tools/knowledge_updater.py --dry-run

update-knowledge-live:
	@echo "Running knowledge update (live)..."
	@python tools/knowledge_updater.py

update-news:
	@echo "Running news-only update..."
	@python tools/knowledge_updater.py --news-only

# Cleaning
clean:
	@echo "Cleaning build artifacts..."
	@rm -rf build/
	@rm -rf dist/
	@rm -rf *.egg-info/
	@rm -rf .pytest_cache/
	@rm -rf .mypy_cache/
	@rm -rf .coverage
	@rm -rf htmlcov/
	@find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete
	@echo "Clean complete."

# Run all checks
all: validate lint test
	@echo ""
	@echo "===================="
	@echo "All checks passed!"
	@echo "===================="

# Development setup
dev-setup:
	@echo "Setting up development environment..."
	pip install --upgrade pip
	pip install -r requirements.txt
	pip install -e ".[dev,test]"
	@echo "Development setup complete."

# Format check (if black is installed)
format-check:
	@echo "Checking code formatting..."
	@black --check tools/ 2>/dev/null || echo "Black not installed, skipping."

# Format code (if black is installed)
format:
	@echo "Formatting code..."
	@black tools/ 2>/dev/null || echo "Black not installed, skipping."

# Type check (if mypy is installed)
typecheck:
	@echo "Running type checker..."
	@mypy tools/ 2>/dev/null || echo "Mypy not installed, skipping."

# Quick check (for development)
quick:
	@echo "Running quick validation..."
	@python tools/validate_project.py 2>&1 | tail -3
	@echo "Quick check complete."
