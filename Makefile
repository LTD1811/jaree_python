.PHONY: help install dev-install lint format type-check security test clean docker-up docker-down

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install production dependencies
	uv sync

dev-install: ## Install all dependencies including dev tools
	uv sync --all-groups

lint: ## Run ruff linting
	uv run ruff check .

lint-fix: ## Run ruff linting with auto-fix
	uv run ruff check . --fix

format: ## Run ruff formatting
	uv run ruff format .

format-check: ## Check if code is formatted
	uv run ruff format --check .

type-check: ## Run mypy type checking
	uv run mypy src --ignore-missing-imports

security: ## Run security checks with bandit
	uv run bandit -r src

complexity: ## Check code complexity with radon
	@echo "=== Cyclomatic Complexity ==="
	@uv run radon cc src -a -nb
	@echo ""
	@echo "=== Maintainability Index ==="
	@uv run radon mi src -nb

test: ## Run tests with coverage
	uv run pytest tests/ --cov=src --cov-report=html --cov-report=term

test-watch: ## Run tests in watch mode
	uv run pytest-watch tests/

ci: lint format-check type-check security test ## Run all CI checks locally

clean: ## Clean up cache and build artifacts
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".ruff_cache" -exec rm -rf {} +
	rm -rf htmlcov/ .coverage coverage.xml bandit-report.json

docker-up: ## Start docker services
	docker compose up --build

docker-down: ## Stop docker services
	docker compose down

pre-commit-install: ## Install pre-commit hooks
	uv pip install pre-commit
	pre-commit install

pre-commit-run: ## Run pre-commit on all files
	pre-commit run --all-files
