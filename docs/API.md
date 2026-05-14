# API Documentation

## Base URL

- **Development**: `http://localhost:8000/api/v1`
- **Production**: `https://api.careercopilot.ai/api/v1`

## Authentication

All API endpoints (except health checks) require authentication via Clerk JWT tokens.

```
Authorization: Bearer <clerk_jwt_token>
```

## Common Response Format

### Success Response

```json
{
  "success": true,
  "data": { ... },
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 150,
    "next_cursor": "abc123"
  }
}
```

### Error Response

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format"
      }
    ]
  }
}
```

## Rate Limiting

| Tier | Requests/min | Requests/hour |
|------|-------------|---------------|
| Free | 30 | 500 |
| Pro | 60 | 2000 |
| Enterprise | 120 | 10000 |

Rate limit headers are included in all responses:

```
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 55
X-RateLimit-Reset: 1704067200
```

---

## Endpoints

### Health Check

#### `GET /health`

Check API health status. No authentication required.

**Response:**
```json
{
  "status": "healthy",
  "version": "0.1.0",
  "services": {
    "database": "connected",
    "redis": "connected",
    "celery": "active"
  }
}
```

---

### Authentication & Users

#### `POST /api/v1/auth/webhook`

Clerk webhook endpoint for user synchronization.

**Headers:**
```
svix-id: <webhook-id>
svix-timestamp: <timestamp>
svix-signature: <signature>
```

#### `GET /api/v1/users/me`

Get the current authenticated user.

**Response:**
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "full_name": "John Doe",
  "avatar_url": "https://...",
  "subscription_tier": "pro",
  "onboarding_completed": true,
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### `PATCH /api/v1/users/me`

Update current user profile.

**Body:**
```json
{
  "full_name": "John Doe",
  "avatar_url": "https://..."
}
```

---

### Profile

#### `GET /api/v1/profile`

Get the user's career profile.

**Response:**
```json
{
  "id": "uuid",
  "headline": "Senior Software Engineer",
  "summary": "10+ years building scalable systems...",
  "location": "San Francisco, CA",
  "years_experience": 10,
  "desired_roles": ["Staff Engineer", "Engineering Manager"],
  "desired_locations": ["San Francisco", "Remote"],
  "salary_min": 200000,
  "salary_max": 280000,
  "remote_preference": "remote_first",
  "skills": [
    {"name": "Python", "level": "expert", "years": 8},
    {"name": "TypeScript", "level": "advanced", "years": 5}
  ],
  "experience": [...],
  "education": [...],
  "completeness_score": 0.85
}
```

#### `PUT /api/v1/profile`

Update the user's career profile.

#### `POST /api/v1/profile/parse-resume`

Upload and parse a resume to populate the profile.

**Content-Type:** `multipart/form-data`

**Body:**
- `file`: Resume file (PDF, DOCX, or TXT)

**Response:**
```json
{
  "task_id": "uuid",
  "status": "processing",
  "message": "Resume parsing started. You will be notified when complete."
}
```

---

### Jobs

#### `GET /api/v1/jobs`

List discovered jobs with filtering and sorting.

**Query Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `q` | string | Search query |
| `location` | string | Location filter |
| `remote` | boolean | Remote jobs only |
| `min_salary` | integer | Minimum salary |
| `source` | string | Job source (linkedin, indeed, etc.) |
| `posted_after` | datetime | Posted after date |
| `sort` | string | Sort field (match_score, posted_at, salary) |
| `cursor` | string | Pagination cursor |
| `per_page` | integer | Results per page (max 50) |

**Response:**
```json
{
  "data": [
    {
      "id": "uuid",
      "title": "Senior Backend Engineer",
      "company_name": "TechCorp",
      "location": "Remote",
      "remote_type": "fully_remote",
      "salary_min": 180000,
      "salary_max": 220000,
      "match_score": 0.92,
      "posted_at": "2024-01-15T00:00:00Z",
      "url": "https://..."
    }
  ],
  "meta": {
    "total": 250,
    "next_cursor": "abc123"
  }
}
```

#### `GET /api/v1/jobs/:id`

Get detailed job information.

#### `POST /api/v1/jobs/:id/match`

Calculate or refresh match score for a specific job.

#### `POST /api/v1/jobs/discover`

Trigger a job discovery run.

**Body:**
```json
{
  "sources": ["linkedin", "indeed", "glassdoor"],
  "keywords": ["senior engineer", "python"],
  "location": "Remote",
  "max_results": 50
}
```

---

### Job Matches

#### `GET /api/v1/matches`

Get all job matches for the current user, sorted by score.

**Query Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `min_score` | float | Minimum match score (0-1) |
| `status` | string | Filter by status (new, saved, applied, rejected) |
| `sort` | string | Sort field (score, posted_at) |

#### `PATCH /api/v1/matches/:id`

Update match status (save, reject, apply).

**Body:**
```json
{
  "status": "saved",
  "user_feedback": "interested"
}
```

---

### Applications

#### `GET /api/v1/applications`

List all applications.

**Query Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `status` | string | Filter by status |
| `stage` | string | Filter by stage |
| `sort` | string | Sort field |

#### `POST /api/v1/applications`

Create a new application.

**Body:**
```json
{
  "job_id": "uuid",
  "status": "preparing",
  "notes": "Referred by John"
}
```

#### `GET /api/v1/applications/:id`

Get application details with full history.

#### `PATCH /api/v1/applications/:id`

Update application status/stage.

**Body:**
```json
{
  "status": "active",
  "stage": "interview_scheduled",
  "next_action": "Prepare for technical interview",
  "next_action_date": "2024-02-01T10:00:00Z"
}
```

#### `DELETE /api/v1/applications/:id`

Delete an application.

---

### Documents

#### `GET /api/v1/documents`

List all documents for the current user.

**Query Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `type` | string | Filter by type (resume, cover_letter, portfolio) |
| `job_id` | uuid | Documents for a specific job |

#### `POST /api/v1/documents/generate`

Generate a new document using AI.

**Body:**
```json
{
  "type": "cover_letter",
  "job_id": "uuid",
  "style": "professional",
  "instructions": "Emphasize leadership experience"
}
```

**Response:**
```json
{
  "task_id": "uuid",
  "status": "generating",
  "estimated_time_seconds": 30
}
```

#### `GET /api/v1/documents/:id`

Get document content and metadata.

#### `PUT /api/v1/documents/:id`

Update document content.

#### `POST /api/v1/documents/:id/export`

Export document to a specific format.

**Body:**
```json
{
  "format": "pdf"
}
```

---

### Companies

#### `GET /api/v1/companies`

List researched companies.

#### `GET /api/v1/companies/:id`

Get detailed company intelligence.

**Response:**
```json
{
  "id": "uuid",
  "name": "TechCorp",
  "domain": "techcorp.com",
  "industry": "Technology",
  "size_range": "501-1000",
  "description": "Leading cloud infrastructure company...",
  "tech_stack": ["Python", "Go", "Kubernetes", "PostgreSQL"],
  "culture_scores": {
    "work_life_balance": 4.2,
    "career_growth": 4.5,
    "compensation": 4.0,
    "management": 3.8
  },
  "glassdoor_rating": 4.2,
  "funding_stage": "Series C",
  "recent_news": [...],
  "key_people": [...]
}
```

#### `POST /api/v1/companies/:id/research`

Trigger AI research for a company.

---

### Campaigns

#### `GET /api/v1/campaigns`

List all outreach campaigns.

#### `POST /api/v1/campaigns`

Create a new outreach campaign.

**Body:**
```json
{
  "name": "Q1 Networking Outreach",
  "type": "email",
  "target_contacts": ["uuid1", "uuid2"],
  "sequence_steps": [
    {
      "day": 0,
      "type": "email",
      "subject": "Quick question about {{company}}",
      "body": "Hi {{first_name}}, ..."
    },
    {
      "day": 3,
      "type": "follow_up",
      "condition": "no_reply",
      "body": "Just following up..."
    }
  ]
}
```

#### `POST /api/v1/campaigns/:id/start`

Start executing a campaign.

#### `POST /api/v1/campaigns/:id/pause`

Pause a running campaign.

#### `GET /api/v1/campaigns/:id/metrics`

Get campaign performance metrics.

---

### Contacts

#### `GET /api/v1/contacts`

List all contacts in the user's network.

#### `POST /api/v1/contacts`

Add a new contact.

#### `POST /api/v1/contacts/:id/enrich`

Enrich contact data using Apollo/Hunter.io.

#### `GET /api/v1/contacts/:id/history`

Get communication history with a contact.

---

### Analytics

#### `GET /api/v1/analytics/overview`

Get dashboard overview metrics.

**Response:**
```json
{
  "total_applications": 45,
  "active_applications": 12,
  "interviews_scheduled": 3,
  "response_rate": 0.27,
  "avg_match_score": 0.78,
  "weekly_activity": [...],
  "pipeline_breakdown": {
    "identified": 20,
    "applied": 15,
    "interviewing": 7,
    "offered": 2,
    "rejected": 10
  }
}
```

#### `GET /api/v1/analytics/market`

Get job market analytics.

**Response:**
```json
{
  "trending_skills": [...],
  "salary_trends": [...],
  "demand_by_location": [...],
  "industry_growth": [...]
}
```

#### `GET /api/v1/analytics/performance`

Get personal performance metrics.

---

### AI Assistant

#### `POST /api/v1/ai/chat`

Send a message to the AI career assistant.

**Body:**
```json
{
  "message": "What should I focus on this week?",
  "context": "job_search"
}
```

#### `POST /api/v1/ai/career-advice`

Get AI career path advice.

**Body:**
```json
{
  "question": "Should I transition to management?",
  "current_role": "Senior Engineer",
  "target_role": "Engineering Manager"
}
```

---

### WebSocket Events

#### Connection

```
ws://localhost:8000/ws?token=<jwt_token>
```

#### Events (Server to Client)

| Event | Description |
|-------|-------------|
| `job.new_match` | New high-score job match found |
| `document.generated` | Document generation completed |
| `application.status_changed` | Application status updated |
| `campaign.response_received` | Response received in campaign |
| `task.completed` | Background task completed |
| `task.failed` | Background task failed |

#### Event Format

```json
{
  "event": "job.new_match",
  "data": {
    "job_id": "uuid",
    "title": "Senior Engineer at TechCorp",
    "match_score": 0.95
  },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

---

### Auto-Application

#### `POST /api/v1/auto-apply`

Submit a job for auto-application (requires human approval).

**Body:**
```json
{
  "job_id": "uuid",
  "resume_id": "uuid",
  "cover_letter_id": "uuid",
  "auto_approve": false
}
```

#### `GET /api/v1/auto-apply/queue`

Get pending auto-applications awaiting approval.

#### `POST /api/v1/auto-apply/:id/approve`

Approve a pending auto-application.

#### `POST /api/v1/auto-apply/:id/reject`

Reject a pending auto-application.

---

### Interview Prep

#### `POST /api/v1/interview-prep/generate`

Generate interview preparation materials.

**Body:**
```json
{
  "job_id": "uuid",
  "company_id": "uuid",
  "interview_type": "technical",
  "focus_areas": ["system_design", "coding"]
}
```

**Response:**
```json
{
  "questions": [
    {
      "question": "Design a URL shortener service",
      "category": "system_design",
      "difficulty": "medium",
      "suggested_answer": "...",
      "tips": [...]
    }
  ],
  "company_insights": [...],
  "preparation_checklist": [...]
}
```
