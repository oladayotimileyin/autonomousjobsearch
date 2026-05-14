.PHONY: help dev up down build logs test lint migrate seed clean

# Default target
help: ## Show this help message
	@echo "AI Career Copilot - Development Commands"
	@echo "========================================="
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Development
dev: ## Start all services in development mode
	docker compose up -d

up: ## Start all services (attached)
	docker compose up

down: ## Stop all services
	docker compose down

build: ## Build all Docker images
	docker compose build

rebuild: ## Rebuild all Docker images (no cache)
	docker compose build --no-cache

logs: ## Tail logs from all services
	docker compose logs -f

logs-backend: ## Tail backend logs
	docker compose logs -f backend

logs-frontend: ## Tail frontend logs
	docker compose logs -f frontend

logs-worker: ## Tail celery worker logs
	docker compose logs -f celery-worker

# Testing
test: ## Run all tests
	docker compose exec backend pytest -v
	docker compose exec frontend npm test

test-backend: ## Run backend tests
	docker compose exec backend pytest -v

test-frontend: ## Run frontend tests
	docker compose exec frontend npm test

test-coverage: ## Run tests with coverage
	docker compose exec backend pytest --cov=app --cov-report=html

# Linting
lint: ## Run all linters
	docker compose exec backend ruff check .
	docker compose exec backend ruff format --check .
	docker compose exec frontend npm run lint

lint-fix: ## Auto-fix lint issues
	docker compose exec backend ruff check --fix .
	docker compose exec backend ruff format .
	docker compose exec frontend npm run lint:fix

# Database
migrate: ## Run database migrations
	docker compose exec backend alembic upgrade head

migrate-create: ## Create a new migration (usage: make migrate-create msg="description")
	docker compose exec backend alembic revision --autogenerate -m "$(msg)"

migrate-down: ## Rollback last migration
	docker compose exec backend alembic downgrade -1

seed: ## Seed the database with sample data
	docker compose exec backend python -m app.scripts.seed

# Utilities
shell-backend: ## Open a shell in the backend container
	docker compose exec backend bash

shell-frontend: ## Open a shell in the frontend container
	docker compose exec frontend sh

shell-db: ## Open a psql shell
	docker compose exec postgres psql -U postgres -d career_copilot

redis-cli: ## Open redis-cli
	docker compose exec redis redis-cli

# Production
prod-up: ## Start production services
	docker compose -f docker-compose.prod.yml up -d

prod-down: ## Stop production services
	docker compose -f docker-compose.prod.yml down

prod-build: ## Build production images
	docker compose -f docker-compose.prod.yml build

# Cleanup
clean: ## Remove all containers, volumes, and images
	docker compose down -v --rmi all
	rm -rf backend/__pycache__ backend/.pytest_cache
	rm -rf frontend/.next frontend/node_modules

reset-db: ## Reset the database (WARNING: destroys all data)
	docker compose down -v
	docker compose up -d postgres redis
	sleep 3
	docker compose exec backend alembic upgrade head
