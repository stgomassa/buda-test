# Makefile for buda test
.PHONY: help install run-dev run-start test clean

# Default target
help:
	@echo "Available commands:"
	@echo "  install         - Install dependencies"
	@echo "  run-dev         - Start the development server with auto-reload"
	@echo "  run-start       - Start the server"
	@echo "  test            - Run all tests"
	@echo "  clean           - Clean up generated files"

# Install all dependencies
install:
	uv sync

# Run the FastAPI server in development mode (with auto-reload)
run-dev:
	@echo "🚀 Starting development server ..."
	@echo "🔗 Server will be available at: http://localhost:8000"
	@echo "📚 API docs at: http://localhost:8000/docs"
	uv run uvicorn porfolio_service.main:app --reload --port 8000

# Run the FastAPI server
run-start:
	@echo "🚀 Starting server ..."
	@echo "🔗 Server will be available at: http://localhost:8000"
	uv run uvicorn porfolio_service.main:app --host 0.0.0.0 --port 8000

# Run tests
test:
	uv run tests/portfolio_balance.py -v


# Clean up generated files
clean:
	rm -rf .pytest_cache/
	rm -rf __pycache__/
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -type d -exec rm -rf {} +