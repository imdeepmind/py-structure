.PHONY: help lint lint-fix format check test clean install

# Default target
help:
	@echo "Available commands:"
	@echo "  make install    - Install dependencies including dev dependencies"
	@echo "  make lint       - Run ruff linter to check code"
	@echo "  make lint-fix   - Run ruff linter and auto-fix issues"
	@echo "  make format     - Format code with ruff"
	@echo "  make check      - Run both linting and formatting checks"
	@echo "  make clean      - Remove cache files and directories"

# Install dependencies
install:
	uv pip install -e ".[dev]"

# Run ruff linter
lint:
	uv run ruff check .

# Run ruff linter with auto-fix
lint-fix:
	uv run ruff check . --fix

# Format code with ruff
format:
	uv run ruff format .

# Check formatting without making changes
format-check:
	uv run ruff format . --check

# Run all checks (linting and formatting)
check: lint format-check
	@echo "All checks passed!"

# Clean up cache files
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
