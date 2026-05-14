# Security Best Practices

## Overview

AI Career Copilot handles sensitive personal data including resumes, job search activity, and communication content. Security is a top priority at every layer of the stack.

## Authentication and Authorization

### Clerk Integration

- All authentication is handled by Clerk (no custom password storage)
- JWT tokens are validated on every API request
- Webhook signatures are verified for all Clerk events
- Session management is handled client-side by Clerk SDK

### Authorization Model

- **Row-Level Security**: Users can only access their own data
- **API-Level**: Every endpoint validates the authenticated user
- **Service-Level**: Internal services use service tokens, never user credentials

### Best Practices

- Never store Clerk tokens in localStorage (use httpOnly cookies)
- Implement token refresh before expiration
- Log all authentication failures
- Rate limit authentication endpoints aggressively

## Data Protection

### Encryption

| Data | At Rest | In Transit |
|------|---------|------------|
| Database | AES-256 (managed DB provider) | TLS 1.3 |
| File Storage (S3) | AES-256 server-side | TLS 1.3 |
| Redis Cache | Not encrypted (ephemeral) | TLS if available |
| API Keys in .env | Not encrypted | N/A (file system) |
| API Keys in production | Encrypted secrets manager | TLS 1.3 |

### Sensitive Data Handling

- User API keys (SerpAPI, etc.) are encrypted before database storage
- PII fields are marked and can be exported/deleted per GDPR
- Resume content is processed in memory, stored encrypted
- Email content in campaigns is stored with user's encryption key

### Data Retention

| Data Type | Retention | Deletion |
|-----------|-----------|----------|
| User account | Until deletion request | 30 days after request |
| Job listings | 90 days after expiration | Automatic |
| Application history | Until user deletes | Immediate |
| AI-generated content | Until user deletes | Immediate |
| Activity logs | 1 year | Automatic |
| Analytics data | Aggregated after 90 days | N/A |

## API Security

### Input Validation

- All inputs validated via Pydantic models with strict types
- File uploads restricted by type and size (max 10MB)
- SQL injection prevented via SQLAlchemy ORM (no raw queries)
- Path traversal prevented by validating file paths

### Rate Limiting

```python
# Per-endpoint rate limits
RATE_LIMITS = {
    "/api/v1/ai/*": "10/minute",       # AI generation (expensive)
    "/api/v1/auto-apply/*": "5/minute", # Auto-application
    "/api/v1/auth/*": "5/minute",       # Auth endpoints
    "/api/v1/*": "60/minute",           # General API
}
```

### CORS Configuration

```python
CORS_CONFIG = {
    "allow_origins": [
        "https://yourdomain.com",
        "https://www.yourdomain.com",
    ],
    "allow_methods": ["GET", "POST", "PUT", "PATCH", "DELETE"],
    "allow_headers": ["Authorization", "Content-Type"],
    "allow_credentials": True,
    "max_age": 600,
}
```

### Headers

All responses include security headers:
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: SAMEORIGIN`
- `X-XSS-Protection: 1; mode=block`
- `Strict-Transport-Security: max-age=31536000; includeSubDomains`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Content-Security-Policy: default-src 'self'`

## Infrastructure Security

### Docker

- Non-root users in production containers
- Minimal base images (Alpine)
- No secrets in Docker images or layers
- Regular image vulnerability scanning
- Read-only file systems where possible

### Network

- Internal services (DB, Redis) not exposed publicly
- Backend only accessible via nginx reverse proxy
- WebSocket connections authenticated via token
- Health check endpoints excluded from rate limiting

### Secret Management

| Environment | Method |
|-------------|--------|
| Development | `.env` files (gitignored) |
| CI/CD | GitHub Actions secrets |
| Railway | Environment variables (encrypted) |
| Vercel | Environment variables (encrypted) |
| Self-hosted | Docker secrets or Vault |

### Database Security

- Connection via SSL in production
- Separate read/write users if scaling
- Regular automated backups
- Point-in-time recovery enabled
- Connection pooling to prevent exhaustion

## Application Security

### XSS Prevention

- React's default JSX escaping handles most cases
- `dangerouslySetInnerHTML` is never used with user input
- Content-Security-Policy headers restrict script sources
- User-generated content is sanitized before display

### CSRF Protection

- SameSite cookie attribute set to `Lax`
- CSRF tokens for state-changing operations
- API uses Bearer token auth (inherently CSRF-safe)

### File Upload Security

- File type validation (magic bytes, not just extension)
- Maximum file size: 10MB
- Files stored in isolated S3 bucket with restricted access
- Virus scanning for uploaded documents
- Generated download URLs are time-limited (15 minutes)

### Third-Party API Security

- API keys rotated quarterly
- Minimum required permissions for each service
- Request/response logging (sensitive data redacted)
- Circuit breaker pattern for external service failures
- Webhook signatures verified for all incoming webhooks

## Browser Automation Security

### Browserbase Sessions

- Each automation session is isolated
- No persistent cookies or sessions between runs
- Screenshot verification before form submission
- Human-in-the-loop approval for all applications
- Session recordings stored encrypted for audit

## Monitoring and Incident Response

### Logging

- Structured JSON logs in production
- Sensitive data automatically redacted from logs
- Request correlation IDs for tracing
- Failed authentication attempts logged with IP

### Alerting

| Event | Response |
|-------|----------|
| Multiple failed auth attempts | Temporary IP block |
| Unusual API usage patterns | Alert + rate limit |
| Database connection failures | Page on-call |
| External service outages | Circuit breaker + fallback |
| Deployment failures | Automatic rollback |

### Incident Response Plan

1. **Detect**: Automated monitoring triggers alert
2. **Assess**: Determine scope and severity
3. **Contain**: Isolate affected systems
4. **Remediate**: Fix the vulnerability
5. **Recover**: Restore normal operations
6. **Review**: Post-incident analysis and improvements

## Compliance Considerations

### GDPR

- Right to access: Users can export all their data
- Right to deletion: Complete data removal within 30 days
- Data portability: Export in standard formats (JSON, CSV)
- Consent tracking: Clear opt-in for data processing
- Privacy policy: Transparent about data usage

### SOC 2 (Future)

- Access controls documented
- Encryption standards met
- Audit logging comprehensive
- Change management process defined
- Incident response plan documented

## Security Checklist for Developers

- [ ] Never commit secrets to version control
- [ ] Validate all user inputs
- [ ] Use parameterized queries (SQLAlchemy ORM)
- [ ] Set appropriate CORS origins
- [ ] Add rate limiting to new endpoints
- [ ] Log security-relevant events
- [ ] Review dependencies for vulnerabilities regularly
- [ ] Test for common OWASP Top 10 vulnerabilities
- [ ] Use HTTPS everywhere in production
- [ ] Keep dependencies updated
