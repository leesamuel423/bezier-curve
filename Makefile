# Makefile for Bézier Curve Visualization Tool

# Python interpreter
PYTHON := python3

# Directories
SRC_DIR := src
TEST_DIR := tests
EXAMPLES_DIR := examples

# Default target
.PHONY: help
help:
	@echo "Bézier Curve Visualization Tool - Available commands:"
	@echo ""
	@echo "  make install      - Install required dependencies"
	@echo "  make run          - Run the main program with default settings"
	@echo "  make interactive  - Run in interactive mode (click to add points)"
	@echo "  make demo         - Run demo with cubic curves"
	@echo "  make demo-higher  - Run demo with higher-degree curves"
	@echo "  make demo-spiral  - Run demo with spiral curve"
	@echo "  make test         - Run all unit tests"
	@echo "  make test-algo    - Run algorithm tests only"
	@echo "  make test-utils   - Run utility tests only"
	@echo "  make verify       - Run verification script"
	@echo "  make examples     - Run all example scripts"
	@echo "  make clean        - Remove generated files and cache"
	@echo "  make format       - Format code with black (if installed)"
	@echo "  make lint         - Run linting with pylint (if installed)"
	@echo ""

# Install dependencies
.PHONY: install
install:
	$(PYTHON) -m pip install -r requirements.txt

# Run main program
.PHONY: run
run:
	$(PYTHON) $(SRC_DIR)/main.py

# Run with specific options
.PHONY: interactive
interactive:
	$(PYTHON) $(SRC_DIR)/main.py --interactive

.PHONY: demo
demo:
	$(PYTHON) $(SRC_DIR)/main.py --demo cubic

.PHONY: demo-higher
demo-higher:
	$(PYTHON) $(SRC_DIR)/main.py --demo higher

.PHONY: demo-spiral
demo-spiral:
	$(PYTHON) $(SRC_DIR)/main.py --demo spiral

.PHONY: demo-random
demo-random:
	$(PYTHON) $(SRC_DIR)/main.py --demo random

# Run with custom points
.PHONY: custom
custom:
	$(PYTHON) $(SRC_DIR)/main.py -p 0 0 1 4 3 4 4 0

# Compare different iteration levels
.PHONY: compare
compare:
	$(PYTHON) $(SRC_DIR)/main.py --demo cubic --compare 1 2 4 6

# Run tests
.PHONY: test
test:
	$(PYTHON) -m unittest discover -s $(TEST_DIR) -p "test_*.py" -v

.PHONY: test-algo
test-algo:
	$(PYTHON) -m unittest $(TEST_DIR)/test_decasteljau.py -v

.PHONY: test-utils
test-utils:
	$(PYTHON) -m unittest $(TEST_DIR)/test_utils.py -v

# Run verification
.PHONY: verify
verify:
	$(PYTHON) $(EXAMPLES_DIR)/demo_verification.py

# Run all examples
.PHONY: examples
examples:
	@echo "Running verification..."
	$(PYTHON) $(EXAMPLES_DIR)/demo_verification.py
	@echo ""
	@echo "Running cubic demo..."
	$(PYTHON) $(EXAMPLES_DIR)/demo_cubic.py

# Clean up
.PHONY: clean
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.png" -delete
	find . -type f -name ".DS_Store" -delete

# Code formatting (optional - requires black)
.PHONY: format
format:
	@which black > /dev/null 2>&1 && black $(SRC_DIR) $(TEST_DIR) $(EXAMPLES_DIR) || echo "black not installed. Install with: pip install black"

# Linting (optional - requires pylint)
.PHONY: lint
lint:
	@which pylint > /dev/null 2>&1 && pylint $(SRC_DIR) || echo "pylint not installed. Install with: pip install pylint"

# Type checking (optional - requires mypy)
.PHONY: typecheck
typecheck:
	@which mypy > /dev/null 2>&1 && mypy $(SRC_DIR) || echo "mypy not installed. Install with: pip install mypy"

# Development setup
.PHONY: dev-setup
dev-setup: install
	$(PYTHON) -m pip install black pylint mypy pytest

# Quick test run
.PHONY: quick
quick:
	$(PYTHON) $(SRC_DIR)/main.py --demo cubic -m 4 --no-show
