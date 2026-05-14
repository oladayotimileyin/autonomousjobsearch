# Development Guide

## Prerequisites

- **Docker** >= 24.0 and Docker Compose >= 2.20
- **Node.js** >= 18.0 (for frontend development without Docker)
- **Python** >= 3.11 (for backend development without Docker)
- **Git** >= 2.40

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/your-org/ai-career-copilot.git
cd ai-career-copilot
```

### 2. Environment Setup

Copy the environment template files:

```bash
# Root environment (shared services)
cp .env.example .env

# Frontend-specific
cp frontend/.env.local.example frontend/.env.local
```

### 3. Configure Required API Keys

At minimum, you need these keys for local development:

| Variable | Required | Get it from |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | [OpenAI Platform](https://platform.openai.com/api-keys) |
| `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY` | Yes | [Clerk Dashboard](https://dashboard.clerk.com) |
| `CLERK_SECRET_KEY` | Yes | [Clerk Dashboard](https://dashboard.clerk.com) |
| `SERPAPI_KEY` | For job search | [SerpAPI](https://serpapi.com) |
| `ANTHROPIC_API_KEY` | Optional | [Anthropic Console](https://console.anthropic.com) |

### 4. Start Services

```bash
# Start all services with Docker Compose
make dev

# Or without Make:
docker compose up -d
```

### 5. Run Database Migrations

```bash
make migrate

# Or manually:
docker compose exec backend alembic upgrade head
```

### 6. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Docs (ReDoc)**: http://localhost:8000/redoc
- **Nginx Proxy**: http://localhost:80

## Environment Variables Reference

### Application Settings

| Variable | Default | Description |
|----------|---------|-------------|
| `APP_NAME` | AI Career Copilot | Application name |
| `APP_ENV` | development | Environment (development/staging/production) |
| `DEBUG` | true | Enable debug mode |
| `LOG_LEVEL` | INFO | Logging level (DEBUG/INFO/WARNING/ERROR) |
| `SECRET_KEY` | - | Application secret for signing tokens |

### Database (PostgreSQL)

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | postgresql+asyncpg://postgres:postgres@postgres:5432/career_copilot | Full connection URL |
| `POSTGRES_USER` | postgres | Database user |
| `POSTGRES_PASSWORD` | postgres | Database password |
| `POSTGRES_DB` | career_copilot | Database name |
| `POSTGRES_HOST` | postgres | Database host (service name in Docker) |
| `POSTGRES_PORT` | 5432 | Database port |

### Redis

| Variable | Default | Description |
|----------|---------|-------------|
| `REDIS_URL` | redis://redis:6379/0 | Redis connection URL |
| `CELERY_BROKER_URL` | redis://redis:6379/1 | Celery broker URL |
| `CELERY_RESULT_BACKEND` | redis://redis:6379/2 | Celery result backend |

### AI Providers

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | - | OpenAI API key |
| `OPENAI_MODEL` | gpt-4-turbo-preview | Default OpenAI model |
| `OPENAI_EMBEDDING_MODEL` | text-embedding-3-small | Embedding model |
| `ANTHROPIC_API_KEY` | - | Anthropic API key |
| `ANTHROPIC_MODEL` | claude-3-sonnet-20240229 | Default Claude model |

### Authentication (Clerk)

| Variable | Default | Description |
|----------|---------|-------------|
| `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY` | - | Clerk frontend key |
| `CLERK_SECRET_KEY` | - | Clerk backend key |
| `CLERK_WEBHOOK_SECRET` | - | Webhook verification secret |

### External APIs

| Variable | Description |
|----------|-------------|
| `SERPAPI_KEY` | SerpAPI key for job search |
| `APOLLO_API_KEY` | Apollo.io for contact enrichment |
| `HUNTER_API_KEY` | Hunter.io for email finding |
| `CLEARBIT_API_KEY` | Clearbit for company enrichment |

### Email Services

| Variable | Description |
|----------|-------------|
| `RESEND_API_KEY` | Resend API key |
| `RESEND_FROM_EMAIL` | Sender email address (Resend) |
| `SENDGRID_API_KEY` | SendGrid API key |
| `SENDGRID_FROM_EMAIL` | Sender email address (SendGrid) |

### Storage

| Variable | Description |
|----------|-------------|
| `AWS_ACCESS_KEY_ID` | AWS access key |
| `AWS_SECRET_ACCESS_KEY` | AWS secret key |
| `AWS_REGION` | AWS region (default: us-east-1) |
| `AWS_S3_BUCKET` | S3 bucket name |
| `SUPABASE_URL` | Supabase project URL |
| `SUPABASE_SERVICE_KEY` | Supabase service key |

### Browser Automation

| Variable | Description |
|----------|-------------|
| `BROWSERBASE_API_KEY` | Browserbase API key |
| `BROWSERBASE_PROJECT_ID` | Browserbase project ID |

## Database Setup

### Initial Setup

The database is automatically created when starting PostgreSQL via Docker Compose. Migrations handle schema creation:

```bash
# Run all pending migrations
make migrate

# Create a new migration after model changes
make migrate-create msg="add user preferences table"

# Rollback the last migration
make migrate-down
```

### Seeding Data

```bash
# Seed with sample data for development
make seed
```

### Direct Database Access

```bash
# Open psql shell
make shell-db

# Or directly:
docker compose exec postgres psql -U postgres -d career_copilot
```

### Resetting the Database

```bash
# WARNING: This destroys all data
make reset-db
```

## Development Workflow

### Backend Development

```bash
# Run backend tests
make test-backend

# Run with coverage
make test-coverage

# Lint code
docker compose exec backend ruff check .

# Auto-fix lint issues
docker compose exec backend ruff check --fix .
docker compose exec backend ruff format .

# Open backend shell
make shell-backend
```

### Frontend Development

```bash
# Run frontend tests
make test-frontend

# Lint code
docker compose exec frontend npm run lint

# Open frontend shell
make shell-frontend
```

### Working Without Docker

#### Backend (Python)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="postgresql+asyncpg://postgres:postgres@localhost:5432/career_copilot"
export REDIS_URL="redis://localhost:6379/0"

# Run the server
uvicorn app.main:app --reload --port 8000
```

#### Frontend (Node.js)

```bash
cd frontend
npm install
npm run dev
```

### Code Style

- **Python**: Ruff for linting and formatting (configured in `pyproject.toml`)
- **TypeScript**: ESLint + Prettier via Next.js config
- **Commits**: Conventional commits (feat:, fix:, chore:, docs:, refactor:)

### Branch Strategy

- `main` - Production-ready code
- `develop` - Integration branch
- `feat/*` - Feature branches
- `fix/*` - Bug fix branches
- `chore/*` - Maintenance branches

### Pull Request Process

1. Create a feature branch from `develop`
2. Make your changes with tests
3. Ensure CI passes (lint, test, build)
4. Request review from at least one team member
5. Squash merge into `develop`

## Troubleshooting

### Docker Issues

**Port conflicts:**
```bash
# Check what's using a port
lsof -i :8000
lsof -i :3000
lsof -i :5432

# Kill the process or change ports in docker-compose.yml
```

**Container won't start:**
```bash
# View logs for a specific service
docker compose logs backend
docker compose logs postgres

# Rebuild from scratch
make clean
make build
make dev
```

**Database connection issues:**
```bash
# Ensure postgres is healthy
docker compose ps
docker compose exec postgres pg_isready

# Reset if corrupted
docker compose down -v
docker compose up -d postgres
```

### Common Errors

**"Module not found" in backend:**
- Ensure you're running inside the Docker container or have activated the virtual environment
- Run `pip install -r requirements.txt` again

**"CLERK_SECRET_KEY not set":**
- Ensure `.env` has the Clerk keys set
- Restart the services after adding keys: `docker compose restart`

**"Connection refused" to PostgreSQL:**
- Wait for the health check to pass: `docker compose ps`
- The database takes a few seconds to initialize on first start

**Redis connection errors:**
- Check Redis is running: `docker compose exec redis redis-cli ping`
- Ensure REDIS_URL matches the Docker service name

### Performance

**Slow Docker builds:**
```bash
# Use BuildKit for faster builds
DOCKER_BUILDKIT=1 docker compose build
```

**High memory usage:**
- Reduce Celery worker concurrency in docker-compose.yml
- Limit PostgreSQL shared_buffers
