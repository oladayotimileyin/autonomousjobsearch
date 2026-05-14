# AI Career Copilot

An AI-powered autonomous job search platform that intelligently discovers opportunities, generates tailored application materials, automates outreach, and provides real-time analytics -- all in one unified workspace.

## Overview

AI Career Copilot transforms the job search from a manual, time-consuming process into an intelligent, automated workflow. Using advanced AI models (GPT-4, Claude), the platform handles everything from resume parsing to personalized outreach campaigns while keeping the user in control with human-in-the-loop approvals.

### Who Is This For?

- **Job Seekers** - Active and passive job seekers looking for their next role
- **Freelancers** - Independent contractors finding new clients and projects
- **Sales Professionals** - SDRs and account executives prospecting for leads
- **Agencies** - Staffing and recruiting agencies managing multiple searches
- **Recruiters** - Internal recruiters sourcing candidates
- **Consultants** - Management and technical consultants finding engagements
- **Remote Workers** - Professionals seeking remote-first opportunities
- **Startup Founders** - Entrepreneurs networking and hiring

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | Next.js 14, React 18, TypeScript, Tailwind CSS |
| **Backend** | FastAPI, Python 3.11, SQLAlchemy 2.0, Pydantic v2 |
| **Database** | PostgreSQL 16 with pgvector |
| **Cache/Queue** | Redis 7, Celery |
| **AI** | OpenAI GPT-4, Claude 3, text-embedding-3-small |
| **Auth** | Clerk |
| **Email** | Resend, SendGrid |
| **Storage** | AWS S3 / Supabase Storage |
| **Browser Automation** | Browserbase, Playwright |
| **Deployment** | Docker, Railway, Vercel |

## Quick Start

### Prerequisites

- Docker >= 24.0 and Docker Compose >= 2.20
- Git

### 1. Clone and Configure

```bash
git clone https://github.com/your-org/ai-career-copilot.git
cd ai-career-copilot
cp .env.example .env
cp frontend/.env.local.example frontend/.env.local
```

### 2. Set Required API Keys

Edit `.env` and add at minimum:
- `OPENAI_API_KEY` - from [OpenAI Platform](https://platform.openai.com)
- `CLERK_SECRET_KEY` - from [Clerk Dashboard](https://dashboard.clerk.com)

Edit `frontend/.env.local` and add:
- `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY` - from Clerk Dashboard

### 3. Start Services

```bash
make dev
```

### 4. Run Migrations

```bash
make migrate
```

### 5. Access the App

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Key Features (20 Deliverables)

1. **AI Resume Parser** - Multi-format parsing with skill extraction
2. **Job Discovery Engine** - Multi-source aggregation with AI matching
3. **Smart Job Matching** - Vector-based semantic scoring
4. **Company Intelligence** - Automated research and culture assessment
5. **Cover Letter Generator** - Job-specific AI generation
6. **Resume Tailoring** - Per-job optimization for ATS
7. **Portfolio Generator** - Case study and project showcase creation
8. **Professional Bio Generator** - Multi-platform brand copy
9. **Email Outreach Automation** - Personalized drip campaigns
10. **LinkedIn Sequencing** - Connection and InMail automation
11. **Interview Prep Engine** - Company-specific question prediction
12. **Networking Planner** - Strategic relationship building
13. **Application Tracker** - Visual pipeline with CRM
14. **Auto-Application** - Browser-based form filling with approval
15. **Follow-up Manager** - Intelligent timing and multi-channel
16. **Document Management** - Secure storage with version control
17. **Market Analytics** - Real-time job market trends
18. **Performance Analytics** - Personal success metrics
19. **Career Path Advisor** - AI trajectory modeling
20. **Campaign Orchestrator** - Multi-channel campaign management

## Project Structure

```
ai-career-copilot/
├── backend/               # FastAPI backend
│   ├── app/
│   │   ├── api/          # API route handlers
│   │   ├── core/         # Config, security, dependencies
│   │   ├── models/       # SQLAlchemy models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── services/     # Business logic
│   │   ├── tasks/        # Celery background tasks
│   │   └── main.py       # Application entry point
│   ├── tests/            # Backend tests
│   ├── alembic/          # Database migrations
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/              # Next.js frontend
│   ├── src/
│   │   ├── app/          # App Router pages
│   │   ├── components/   # React components
│   │   └── lib/          # Utilities and API client
│   ├── Dockerfile
│   └── package.json
├── docker/                # Docker configurations
│   └── nginx/            # Nginx reverse proxy
├── docs/                  # Documentation
│   ├── ARCHITECTURE.md   # System design and all 20 deliverables
│   ├── API.md            # Full API documentation
│   ├── DEPLOYMENT.md     # Deployment guides
│   ├── DEVELOPMENT.md    # Local development setup
│   ├── SECURITY.md       # Security best practices
│   └── SCALING.md        # Scaling strategy
├── docker-compose.yml     # Local development
├── docker-compose.prod.yml # Production deployment
├── Makefile              # Development commands
└── .github/workflows/    # CI/CD pipelines
```

## Development Commands

```bash
make help          # Show all available commands
make dev           # Start all services (detached)
make down          # Stop all services
make logs          # Tail all logs
make test          # Run all tests
make lint          # Run linters
make migrate       # Run database migrations
make shell-backend # Open backend shell
make shell-db      # Open database shell
```

## Documentation

- [Architecture](docs/ARCHITECTURE.md) - System design, database schema, AI workflows
- [Development](docs/DEVELOPMENT.md) - Local setup, environment variables, workflow
- [API Reference](docs/API.md) - Full endpoint documentation
- [Deployment](docs/DEPLOYMENT.md) - Vercel, Railway, Render, Fly.io, Docker guides
- [Security](docs/SECURITY.md) - Security practices and compliance
- [Scaling](docs/SCALING.md) - Scaling roadmap and cost optimization

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feat/amazing-feature`)
5. Open a Pull Request

Please follow [Conventional Commits](https://www.conventionalcommits.org/) for commit messages.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
