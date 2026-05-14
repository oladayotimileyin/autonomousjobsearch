# Deployment Guide

## Overview

AI Career Copilot supports multiple deployment targets. Choose based on your needs:

| Platform | Best For | Cost | Complexity |
|----------|----------|------|------------|
| **Railway** | Quick MVP, team projects | $5-50/mo | Low |
| **Vercel + Railway** | Optimal frontend + backend split | $0-40/mo | Low |
| **Render** | Full-stack with managed DB | $7-50/mo | Low |
| **Fly.io** | Global edge deployment | $5-30/mo | Medium |
| **Docker (Self-hosted)** | Full control, enterprise | Varies | High |

---

## Vercel (Frontend)

Best for the Next.js frontend with automatic deployments.

### Setup

1. **Connect Repository**
   - Go to [vercel.com](https://vercel.com) and import your GitHub repo
   - Set the root directory to `frontend`
   - Framework preset: Next.js

2. **Environment Variables**
   Add these in Vercel dashboard (Settings > Environment Variables):

   ```
   NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_live_...
   CLERK_SECRET_KEY=sk_live_...
   NEXT_PUBLIC_API_URL=https://api.yourdomain.com
   NEXT_PUBLIC_APP_URL=https://yourdomain.com
   NEXT_PUBLIC_WS_URL=wss://api.yourdomain.com/ws
   NEXT_PUBLIC_CLERK_SIGN_IN_URL=/sign-in
   NEXT_PUBLIC_CLERK_SIGN_UP_URL=/sign-up
   NEXT_PUBLIC_CLERK_AFTER_SIGN_IN_URL=/dashboard
   NEXT_PUBLIC_CLERK_AFTER_SIGN_UP_URL=/onboarding
   ```

3. **Custom Domain**
   - Add your domain in Vercel dashboard
   - Update DNS records as instructed

4. **Build Settings**
   ```
   Build Command: npm run build
   Output Directory: .next
   Install Command: npm ci
   ```

### Vercel Configuration

Create `frontend/vercel.json`:
```json
{
  "framework": "nextjs",
  "regions": ["iad1"],
  "headers": [
    {
      "source": "/api/(.*)",
      "headers": [
        { "key": "Cache-Control", "value": "no-store" }
      ]
    }
  ]
}
```

---

## Railway (Backend + Services)

Best for the FastAPI backend, PostgreSQL, and Redis.

### Setup

1. **Create Project**
   - Go to [railway.app](https://railway.app) and create a new project
   - Connect your GitHub repository

2. **Add Services**

   **Backend API:**
   - New Service > GitHub Repo
   - Root directory: `backend`
   - Start command: `gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT`

   **PostgreSQL:**
   - New Service > Database > PostgreSQL
   - Railway automatically provisions and provides `DATABASE_URL`

   **Redis:**
   - New Service > Database > Redis
   - Railway automatically provisions and provides `REDIS_URL`

   **Celery Worker:**
   - New Service > GitHub Repo
   - Root directory: `backend`
   - Start command: `celery -A app.worker worker --loglevel=warning --concurrency=4`

   **Celery Beat:**
   - New Service > GitHub Repo
   - Root directory: `backend`
   - Start command: `celery -A app.worker beat --loglevel=warning`

3. **Environment Variables**
   Set in Railway dashboard for the backend service:

   ```
   APP_ENV=production
   DEBUG=false
   SECRET_KEY=<generate-secure-key>
   DATABASE_URL=${{Postgres.DATABASE_URL}}
   REDIS_URL=${{Redis.REDIS_URL}}
   CELERY_BROKER_URL=${{Redis.REDIS_URL}}
   OPENAI_API_KEY=sk-...
   ANTHROPIC_API_KEY=sk-ant-...
   CLERK_SECRET_KEY=sk_live_...
   CLERK_WEBHOOK_SECRET=whsec_...
   SERPAPI_KEY=...
   RESEND_API_KEY=re_...
   AWS_ACCESS_KEY_ID=...
   AWS_SECRET_ACCESS_KEY=...
   AWS_S3_BUCKET=...
   ```

4. **Custom Domain**
   - Add domain in service settings
   - Point DNS to Railway's provided target

5. **Networking**
   - Enable public networking for the backend API service
   - Keep PostgreSQL and Redis as internal-only

### Railway Configuration

Create `backend/railway.toml`:
```toml
[build]
builder = "dockerfile"
dockerfilePath = "Dockerfile"

[deploy]
startCommand = "gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT"
healthcheckPath = "/health"
healthcheckTimeout = 30
restartPolicyType = "on_failure"
restartPolicyMaxRetries = 3
```

---

## Render

Full-stack deployment with managed databases.

### Setup

1. **Create Services**

   **Backend (Web Service):**
   - New > Web Service
   - Root directory: `backend`
   - Runtime: Docker
   - Instance type: Starter ($7/mo) or Standard ($25/mo)

   **Frontend (Web Service):**
   - New > Web Service
   - Root directory: `frontend`
   - Runtime: Node
   - Build command: `npm ci && npm run build`
   - Start command: `npm start`

   **PostgreSQL:**
   - New > PostgreSQL
   - Plan: Starter ($7/mo) or Standard ($25/mo)

   **Redis:**
   - New > Redis
   - Plan: Starter ($7/mo)

   **Celery Worker (Background Worker):**
   - New > Background Worker
   - Root directory: `backend`
   - Runtime: Docker
   - Start command: `celery -A app.worker worker --loglevel=warning`

2. **Environment Groups**
   Create a shared environment group with common variables.

3. **Blueprint (render.yaml)**

```yaml
services:
  - type: web
    name: career-copilot-api
    runtime: docker
    dockerfilePath: ./backend/Dockerfile
    dockerContext: ./backend
    envVars:
      - key: DATABASE_URL
        fromDatabase:
          name: career-copilot-db
          property: connectionString
      - key: REDIS_URL
        fromService:
          name: career-copilot-redis
          type: redis
          property: connectionString

  - type: web
    name: career-copilot-frontend
    runtime: node
    buildCommand: cd frontend && npm ci && npm run build
    startCommand: cd frontend && npm start
    envVars:
      - key: NEXT_PUBLIC_API_URL
        value: https://career-copilot-api.onrender.com

  - type: worker
    name: career-copilot-worker
    runtime: docker
    dockerfilePath: ./backend/Dockerfile
    dockerContext: ./backend
    startCommand: celery -A app.worker worker --loglevel=warning

databases:
  - name: career-copilot-db
    plan: starter
    postgresMajorVersion: 16
```

---

## Fly.io

Edge deployment with global distribution.

### Setup

1. **Install Fly CLI**
   ```bash
   curl -L https://fly.io/install.sh | sh
   fly auth login
   ```

2. **Backend Deployment**

   Create `backend/fly.toml`:
   ```toml
   app = "career-copilot-api"
   primary_region = "iad"

   [build]
     dockerfile = "Dockerfile"

   [env]
     APP_ENV = "production"
     PORT = "8080"

   [http_service]
     internal_port = 8080
     force_https = true
     auto_stop_machines = true
     auto_start_machines = true
     min_machines_running = 1

   [[services]]
     internal_port = 8080
     protocol = "tcp"

     [[services.ports]]
       port = 80
       handlers = ["http"]

     [[services.ports]]
       port = 443
       handlers = ["tls", "http"]

     [services.concurrency]
       type = "connections"
       hard_limit = 25
       soft_limit = 20

   [[vm]]
     cpu_kind = "shared"
     cpus = 1
     memory_mb = 512
   ```

3. **Create and Deploy**
   ```bash
   cd backend
   fly launch --no-deploy
   fly secrets set DATABASE_URL="..." REDIS_URL="..." OPENAI_API_KEY="..."
   fly deploy
   ```

4. **Database (Fly Postgres)**
   ```bash
   fly postgres create --name career-copilot-db
   fly postgres attach career-copilot-db
   ```

5. **Redis (Fly Redis / Upstash)**
   ```bash
   fly redis create --name career-copilot-redis
   ```

6. **Frontend on Fly**

   Create `frontend/fly.toml`:
   ```toml
   app = "career-copilot-web"
   primary_region = "iad"

   [build]
     dockerfile = "Dockerfile"

   [env]
     NODE_ENV = "production"

   [http_service]
     internal_port = 3000
     force_https = true
     auto_stop_machines = true
     auto_start_machines = true
     min_machines_running = 1
   ```

---

## Docker (Self-Hosted)

Full control deployment using Docker Compose on your own infrastructure.

### Prerequisites

- Linux server (Ubuntu 22.04+ recommended)
- Docker >= 24.0
- Docker Compose >= 2.20
- Domain name with DNS configured
- SSL certificate (Let's Encrypt recommended)

### Setup

1. **Server Preparation**
   ```bash
   # Update system
   sudo apt update && sudo apt upgrade -y

   # Install Docker
   curl -fsSL https://get.docker.com | sh
   sudo usermod -aG docker $USER

   # Install Docker Compose
   sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
   sudo chmod +x /usr/local/bin/docker-compose
   ```

2. **Clone and Configure**
   ```bash
   git clone https://github.com/your-org/ai-career-copilot.git
   cd ai-career-copilot

   # Create production environment file
   cp .env.example .env
   # Edit .env with production values
   nano .env
   ```

3. **SSL Setup (Let's Encrypt)**
   ```bash
   # Install certbot
   sudo apt install certbot

   # Get certificate
   sudo certbot certonly --standalone -d yourdomain.com -d api.yourdomain.com

   # Copy certs for nginx
   mkdir -p docker/nginx/ssl
   sudo cp /etc/letsencrypt/live/yourdomain.com/fullchain.pem docker/nginx/ssl/
   sudo cp /etc/letsencrypt/live/yourdomain.com/privkey.pem docker/nginx/ssl/
   ```

4. **Deploy**
   ```bash
   # Build and start
   docker compose -f docker-compose.prod.yml up -d

   # Run migrations
   docker compose -f docker-compose.prod.yml exec backend alembic upgrade head

   # Check status
   docker compose -f docker-compose.prod.yml ps
   ```

5. **Monitoring**
   ```bash
   # View logs
   docker compose -f docker-compose.prod.yml logs -f

   # Check health
   curl http://localhost:8000/health
   ```

### Production Nginx Config

Update `docker/nginx/nginx.conf` for production with SSL:

```nginx
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/nginx/ssl/fullchain.pem;
    ssl_certificate_key /etc/nginx/ssl/privkey.pem;

    # ... (same location blocks as development)
}
```

### Backup Strategy

```bash
# Database backup
docker compose exec postgres pg_dump -U postgres career_copilot > backup.sql

# Automated daily backups (cron)
0 2 * * * docker compose -f /path/to/docker-compose.prod.yml exec -T postgres pg_dump -U postgres career_copilot | gzip > /backups/db-$(date +\%Y\%m\%d).sql.gz
```

---

## Post-Deployment Checklist

- [ ] All environment variables set correctly
- [ ] Database migrations ran successfully
- [ ] Health check endpoint responding
- [ ] SSL/TLS configured and verified
- [ ] Clerk webhook URL updated
- [ ] Custom domain configured
- [ ] Monitoring/alerting set up
- [ ] Backup strategy in place
- [ ] Rate limiting configured
- [ ] CORS origins updated for production domain
- [ ] Error tracking (Sentry) configured
- [ ] Log aggregation set up
