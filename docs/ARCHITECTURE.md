# Architecture

## System Overview

AI Career Copilot is built as a modular monorepo with clear separation between the frontend (Next.js), backend API (FastAPI), background workers (Celery), and external service integrations. The system follows an API-first design with event-driven background processing.

```
+-------------------+     +-------------------+     +-------------------+
|                   |     |                   |     |                   |
|   Next.js App     |---->|   FastAPI Backend  |---->|   PostgreSQL      |
|   (Frontend)      |     |   (API + WS)      |     |   (Primary DB)    |
|                   |     |                   |     |                   |
+-------------------+     +-------------------+     +-------------------+
                                |       |
                                |       v
                                |  +-------------------+
                                |  |                   |
                                |  |   Redis           |
                                |  |   (Cache + Queue) |
                                |  |                   |
                                |  +-------------------+
                                |           |
                                v           v
                          +-------------------+
                          |                   |
                          |   Celery Workers  |
                          |   (Background)    |
                          |                   |
                          +-------------------+
                                    |
                    +---------------+---------------+
                    |               |               |
                    v               v               v
            +-----------+   +-----------+   +-----------+
            | AI APIs   |   | Job APIs  |   | Email     |
            | OpenAI    |   | SerpAPI   |   | Resend    |
            | Claude    |   | Apollo    |   | SendGrid  |
            +-----------+   +-----------+   +-----------+
```

## The 20 Deliverables

The AI Career Copilot platform delivers 20 core capabilities organized into functional domains:

### Domain 1: Profile and Intelligence (Deliverables 1-4)

**1. AI Resume Parser and Profile Builder**
- Multi-format document parsing (PDF, DOCX, plain text)
- AI-powered skill extraction and categorization
- Experience timeline construction
- Education and certification detection
- Strength/weakness analysis
- Profile completeness scoring

**2. Intelligent Job Discovery Engine**
- Multi-source job aggregation (LinkedIn, Indeed, Glassdoor, company sites)
- AI-powered job matching with semantic similarity
- Real-time job alerts based on preference evolution
- Company research and culture fit scoring
- Salary range estimation and negotiation insights
- Geographic and remote-work preference filtering

**3. Smart Job Matching and Scoring**
- Vector-based semantic matching using embeddings
- Multi-dimensional scoring (skills, experience, culture, growth)
- Personalized ranking algorithms
- Gap analysis between profile and job requirements
- Explainable match scores with reasoning
- Learning from user feedback (accept/reject patterns)

**4. Company Intelligence Database**
- Automated company research and profiling
- Culture assessment from reviews and social signals
- Growth trajectory analysis
- Tech stack identification
- Key employee and decision-maker mapping
- News and funding event tracking

### Domain 2: Content Generation (Deliverables 5-8)

**5. AI Cover Letter Generator**
- Job-specific cover letter generation
- Multiple tone and style options
- Company culture-aware language
- Achievement highlighting and quantification
- Version control and A/B testing
- Template library with customization

**6. Resume Tailoring Engine**
- Per-job resume optimization
- Keyword optimization for ATS systems
- Achievement rewriting for relevance
- Format and layout suggestions
- Multiple export formats (PDF, DOCX)
- Before/after comparison view

**7. Portfolio and Case Study Generator**
- Project description enhancement
- Impact quantification suggestions
- Visual portfolio page generation
- Technical depth calibration by audience
- Industry-specific case study templates
- Link and media management

**8. Professional Bio and Brand Generator**
- Multi-platform bio generation (LinkedIn, Twitter, personal site)
- Consistent brand voice across channels
- Keyword optimization for discoverability
- Achievement-focused narrative construction
- Regular refresh suggestions based on new accomplishments

### Domain 3: Outreach and Communication (Deliverables 9-12)

**9. Email Outreach Automation**
- Personalized cold email generation
- Multi-step drip campaign creation
- Optimal send time calculation
- Response tracking and analytics
- Template library with personalization tokens
- A/B testing for subject lines and content

**10. LinkedIn Message Sequencing**
- Connection request message generation
- Follow-up sequence automation
- InMail optimization
- Response-based branching logic
- Network analysis for warm introductions
- Engagement tracking

**11. Interview Preparation Engine**
- Company-specific question prediction
- STAR method response generator
- Technical interview prep (coding, system design)
- Behavioral question bank with personalized answers
- Mock interview scheduling
- Feedback and improvement tracking

**12. Networking Strategy Planner**
- Event recommendation engine
- Target contact identification
- Conversation starter generation
- Follow-up reminder system
- Relationship strength tracking
- Networking ROI analytics

### Domain 4: Automation and Tracking (Deliverables 13-16)

**13. Application Tracker and CRM**
- Visual pipeline (Kanban board)
- Status tracking with timeline
- Communication history per application
- Document version management
- Reminder and deadline system
- Analytics and conversion metrics

**14. Browser-Based Auto-Application**
- Browserbase-powered form filling
- Multi-platform support (LinkedIn Easy Apply, company portals)
- Human-in-the-loop approval workflow
- Screenshot verification
- Error recovery and retry logic
- Application confirmation tracking

**15. Schedule and Follow-up Manager**
- Intelligent follow-up timing
- Multi-channel follow-up (email, LinkedIn, phone)
- Calendar integration for interviews
- Preparation reminder workflows
- Thank-you note automation
- Rejection response handling

**16. Document Management System**
- Secure cloud storage (S3/Supabase)
- Version control for all documents
- Template management
- Sharing and permissions
- Format conversion
- Expiration and refresh alerts

### Domain 5: Analytics and Optimization (Deliverables 17-20)

**17. Job Market Analytics Dashboard**
- Real-time market trend analysis
- Salary benchmarking
- Skill demand forecasting
- Geographic opportunity mapping
- Industry growth indicators
- Competitive landscape analysis

**18. Personal Performance Analytics**
- Application success rates
- Response rate by channel
- Interview conversion metrics
- Time-to-hire tracking
- A/B test results for materials
- Weekly progress reports

**19. AI Career Path Advisor**
- Career trajectory modeling
- Skill gap analysis and learning recommendations
- Transition feasibility scoring
- Salary progression forecasting
- Industry pivot suggestions
- Mentorship matching

**20. Multi-Channel Campaign Orchestrator**
- Cross-channel campaign management
- Unified inbox for all communications
- Priority scoring for responses
- Campaign performance comparison
- Budget allocation optimization
- ROI tracking per channel

## Database Schema

### Core Tables

```sql
-- Users and Authentication
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    clerk_id VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    avatar_url TEXT,
    subscription_tier VARCHAR(50) DEFAULT 'free',
    onboarding_completed BOOLEAN DEFAULT false,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- User Profiles (parsed resume data)
CREATE TABLE profiles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    headline VARCHAR(500),
    summary TEXT,
    location VARCHAR(255),
    years_experience INTEGER,
    desired_roles TEXT[],
    desired_locations TEXT[],
    salary_min INTEGER,
    salary_max INTEGER,
    remote_preference VARCHAR(50),
    skills JSONB DEFAULT '[]',
    experience JSONB DEFAULT '[]',
    education JSONB DEFAULT '[]',
    certifications JSONB DEFAULT '[]',
    completeness_score FLOAT DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Jobs discovered
CREATE TABLE jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    external_id VARCHAR(255),
    source VARCHAR(100) NOT NULL,
    title VARCHAR(500) NOT NULL,
    company_name VARCHAR(255) NOT NULL,
    company_id UUID REFERENCES companies(id),
    location VARCHAR(255),
    remote_type VARCHAR(50),
    description TEXT,
    requirements TEXT[],
    salary_min INTEGER,
    salary_max INTEGER,
    salary_currency VARCHAR(10) DEFAULT 'USD',
    url TEXT,
    posted_at TIMESTAMP WITH TIME ZONE,
    expires_at TIMESTAMP WITH TIME ZONE,
    embedding VECTOR(1536),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Job matches (user <-> job scoring)
CREATE TABLE job_matches (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    job_id UUID REFERENCES jobs(id) ON DELETE CASCADE,
    overall_score FLOAT NOT NULL,
    skill_score FLOAT,
    experience_score FLOAT,
    culture_score FLOAT,
    growth_score FLOAT,
    explanation TEXT,
    status VARCHAR(50) DEFAULT 'new',
    user_feedback VARCHAR(50),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(user_id, job_id)
);

-- Companies
CREATE TABLE companies (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    domain VARCHAR(255),
    industry VARCHAR(255),
    size_range VARCHAR(100),
    description TEXT,
    tech_stack TEXT[],
    culture_scores JSONB,
    glassdoor_rating FLOAT,
    funding_stage VARCHAR(100),
    logo_url TEXT,
    linkedin_url TEXT,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Applications
CREATE TABLE applications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    job_id UUID REFERENCES jobs(id),
    status VARCHAR(50) DEFAULT 'draft',
    stage VARCHAR(50) DEFAULT 'identified',
    applied_at TIMESTAMP WITH TIME ZONE,
    resume_version_id UUID,
    cover_letter_id UUID,
    notes TEXT,
    next_action VARCHAR(255),
    next_action_date TIMESTAMP WITH TIME ZONE,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Generated Documents (resumes, cover letters, etc.)
CREATE TABLE documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    type VARCHAR(50) NOT NULL,
    title VARCHAR(255),
    content TEXT,
    file_url TEXT,
    file_format VARCHAR(20),
    version INTEGER DEFAULT 1,
    parent_id UUID REFERENCES documents(id),
    job_id UUID REFERENCES jobs(id),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Email Campaigns
CREATE TABLE campaigns (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    type VARCHAR(50) NOT NULL,
    status VARCHAR(50) DEFAULT 'draft',
    target_contacts JSONB DEFAULT '[]',
    sequence_steps JSONB DEFAULT '[]',
    metrics JSONB DEFAULT '{}',
    started_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Contacts (networking targets)
CREATE TABLE contacts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    full_name VARCHAR(255) NOT NULL,
    email VARCHAR(255),
    linkedin_url TEXT,
    company VARCHAR(255),
    title VARCHAR(255),
    relationship_strength FLOAT DEFAULT 0,
    last_contacted_at TIMESTAMP WITH TIME ZONE,
    notes TEXT,
    tags TEXT[],
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Activity Log
CREATE TABLE activities (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    type VARCHAR(100) NOT NULL,
    title VARCHAR(500),
    description TEXT,
    entity_type VARCHAR(50),
    entity_id UUID,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### Indexes

```sql
CREATE INDEX idx_jobs_embedding ON jobs USING ivfflat (embedding vector_cosine_ops);
CREATE INDEX idx_jobs_source ON jobs(source);
CREATE INDEX idx_jobs_posted_at ON jobs(posted_at DESC);
CREATE INDEX idx_job_matches_user_score ON job_matches(user_id, overall_score DESC);
CREATE INDEX idx_applications_user_status ON applications(user_id, status);
CREATE INDEX idx_documents_user_type ON documents(user_id, type);
CREATE INDEX idx_activities_user_created ON activities(user_id, created_at DESC);
CREATE INDEX idx_contacts_user ON contacts(user_id);
CREATE INDEX idx_campaigns_user_status ON campaigns(user_id, status);
```

## AI Workflow Design

### Resume Parsing Pipeline

```
Upload -> File Type Detection -> Text Extraction -> AI Analysis -> Structured Data -> Profile Update
                                                        |
                                                        v
                                              Skills Extraction
                                              Experience Parsing
                                              Education Parsing
                                              Achievement Identification
```

### Job Matching Pipeline

```
New Job Ingested -> Generate Embedding -> Compare to User Profile Embedding
                                                    |
                                                    v
                                          Multi-Factor Scoring:
                                          - Skill match (0.35 weight)
                                          - Experience match (0.25 weight)
                                          - Culture fit (0.20 weight)
                                          - Growth potential (0.20 weight)
                                                    |
                                                    v
                                          Threshold Filter (>0.6) -> Notify User
```

### Content Generation Pipeline

```
User Request + Context -> Template Selection -> AI Generation -> Quality Check -> User Review -> Finalize
                                                    |
                                                    v
                                          Context includes:
                                          - User profile
                                          - Target job details
                                          - Company research
                                          - Previous feedback
                                          - Style preferences
```

### Outreach Automation Pipeline

```
Campaign Created -> Contact Enrichment -> Message Generation -> Schedule -> Send -> Track
                                                |                                      |
                                                v                                      v
                                        Personalization:                    Response Detection:
                                        - Name, company                    - Positive -> Notify
                                        - Mutual connections               - Negative -> Stop
                                        - Recent news                      - No reply -> Next step
                                        - Shared interests
```

## Queue Design (Celery)

### Task Categories

| Queue | Priority | Tasks |
|-------|----------|-------|
| `default` | Normal | General background tasks |
| `ai` | High | AI generation (resume, cover letter, emails) |
| `scraping` | Normal | Job scraping, company research |
| `email` | High | Email sending, campaign steps |
| `analytics` | Low | Report generation, metric calculation |
| `maintenance` | Low | Cleanup, data refresh, health checks |

### Scheduled Tasks (Celery Beat)

| Task | Schedule | Description |
|------|----------|-------------|
| `discover_new_jobs` | Every 30 min | Scan all sources for new job listings |
| `update_match_scores` | Every 1 hour | Recalculate match scores for new jobs |
| `send_daily_digest` | Daily 8am | Send personalized job digest emails |
| `refresh_company_data` | Daily 2am | Update company profiles and ratings |
| `cleanup_expired_jobs` | Daily 3am | Archive expired job listings |
| `generate_weekly_report` | Weekly Monday 9am | Generate performance analytics |
| `campaign_processor` | Every 5 min | Process next steps in active campaigns |
| `follow_up_checker` | Every 15 min | Check for needed follow-ups |

### Task Retry Policy

```python
CELERY_TASK_ANNOTATIONS = {
    'app.tasks.ai.*': {
        'rate_limit': '30/m',
        'max_retries': 3,
        'retry_backoff': True,
    },
    'app.tasks.email.*': {
        'rate_limit': '10/s',
        'max_retries': 5,
        'retry_backoff': True,
    },
    'app.tasks.scraping.*': {
        'rate_limit': '5/m',
        'max_retries': 3,
        'retry_backoff': True,
        'retry_backoff_max': 600,
    },
}
```

## API Design Principles

1. **RESTful** - Standard HTTP methods and status codes
2. **Versioned** - All endpoints under `/api/v1/`
3. **Paginated** - Cursor-based pagination for lists
4. **Rate Limited** - Per-user and per-endpoint limits
5. **Authenticated** - JWT via Clerk with role-based access
6. **WebSocket** - Real-time updates for long-running tasks
7. **Idempotent** - Safe to retry failed requests

## Security Architecture

- JWT-based authentication via Clerk
- Row-level security (users can only access their own data)
- API rate limiting per user tier
- Input validation via Pydantic models
- SQL injection prevention via SQLAlchemy ORM
- XSS prevention via React's default escaping
- CORS configured for allowed origins only
- Environment-based secret management
- Encryption at rest for sensitive data (API keys, tokens)
- Audit logging for sensitive operations

## Monitoring and Observability

- Structured logging (JSON format in production)
- Request tracing with correlation IDs
- Sentry for error tracking
- Custom metrics for business KPIs
- Health check endpoints for all services
- Database connection pool monitoring
- Queue depth and processing time metrics
