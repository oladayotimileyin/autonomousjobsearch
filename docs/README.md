# AI Career Copilot - Documentation

Welcome to the AI Career Copilot documentation. This directory contains comprehensive documentation for the entire platform.

## Documentation Index

| Document | Description |
|----------|-------------|
| [ARCHITECTURE.md](./ARCHITECTURE.md) | System design, database schema, AI workflows, queue design, all 20 deliverables |
| [DEVELOPMENT.md](./DEVELOPMENT.md) | Local setup, environment variables, database setup, development workflow |
| [API.md](./API.md) | Full API documentation for all endpoints |
| [DEPLOYMENT.md](./DEPLOYMENT.md) | Deployment guides for Vercel, Railway, Render, Fly.io, Docker |
| [SECURITY.md](./SECURITY.md) | Security best practices and considerations |
| [SCALING.md](./SCALING.md) | Scaling roadmap and cost optimization |

## Quick Links

- **Getting Started**: See [DEVELOPMENT.md](./DEVELOPMENT.md) for local setup
- **API Reference**: See [API.md](./API.md) for endpoint documentation
- **Deploying**: See [DEPLOYMENT.md](./DEPLOYMENT.md) for production deployment
- **Contributing**: See the root [README.md](../README.md) for contribution guidelines

## Project Overview

AI Career Copilot is a full-stack SaaS platform that autonomously manages job searches using AI. It combines intelligent job discovery, automated application materials, smart outreach campaigns, and real-time analytics into a single unified platform.

### Target Users

- **Job Seekers** - Active and passive job seekers looking for their next role
- **Freelancers** - Independent contractors finding new clients and projects
- **Sales Professionals** - SDRs and account executives prospecting for leads
- **Agencies** - Staffing and recruiting agencies managing multiple searches
- **Recruiters** - Internal recruiters sourcing candidates
- **Consultants** - Management and technical consultants finding engagements
- **Remote Workers** - Professionals seeking remote-first opportunities
- **Startup Founders** - Entrepreneurs networking and hiring

### Technology Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 14, React 18, TypeScript, Tailwind CSS |
| Backend | FastAPI, Python 3.11, SQLAlchemy, Pydantic |
| Database | PostgreSQL 16 |
| Cache/Queue | Redis 7, Celery |
| AI | OpenAI GPT-4, Claude 3, Embeddings |
| Auth | Clerk |
| Email | Resend, SendGrid |
| Storage | AWS S3 / Supabase |
| Browser Automation | Browserbase, Playwright |
| Deployment | Docker, Railway, Vercel |
