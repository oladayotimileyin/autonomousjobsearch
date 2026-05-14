# Scaling Strategy

## Current Architecture Capacity

The initial architecture supports approximately:
- 1,000 active users
- 10,000 daily API requests
- 500 background tasks/hour
- 100 concurrent WebSocket connections

## Scaling Roadmap

### Phase 1: Vertical Scaling (0-1,000 users)

**Timeline**: Launch to 3 months

**Infrastructure**:
- Single server or small Railway/Render deployment
- PostgreSQL: 1 instance, 4GB RAM
- Redis: 1 instance, 256MB
- Celery: 2-4 workers

**Cost Estimate**: $30-80/month

**Optimizations**:
- Database connection pooling (pgBouncer or SQLAlchemy pool)
- Redis caching for frequently accessed data (profiles, job matches)
- Lazy loading for AI-generated content
- Image/document CDN for static assets

### Phase 2: Horizontal Scaling (1,000-10,000 users)

**Timeline**: 3-9 months

**Infrastructure**:
- Multiple backend instances behind load balancer
- PostgreSQL: Primary + read replicas
- Redis: Dedicated instances for cache vs. queue
- Celery: 8-16 workers across multiple nodes

**Cost Estimate**: $200-500/month

**Changes Required**:
- Session affinity for WebSocket connections
- Database read/write splitting
- Separate Redis instances (cache, queue, sessions)
- Worker autoscaling based on queue depth
- CDN for frontend assets (Vercel handles this)

**Database Optimizations**:
```sql
-- Partition large tables by date
CREATE TABLE jobs_2024_q1 PARTITION OF jobs
    FOR VALUES FROM ('2024-01-01') TO ('2024-04-01');

-- Materialized views for analytics
CREATE MATERIALIZED VIEW user_stats AS
SELECT
    user_id,
    COUNT(DISTINCT a.id) as total_applications,
    COUNT(DISTINCT a.id) FILTER (WHERE a.status = 'active') as active_applications,
    AVG(jm.overall_score) as avg_match_score
FROM users u
LEFT JOIN applications a ON u.id = a.user_id
LEFT JOIN job_matches jm ON u.id = jm.user_id
GROUP BY user_id;
```

### Phase 3: Distributed Architecture (10,000-100,000 users)

**Timeline**: 9-18 months

**Infrastructure**:
- Kubernetes cluster or managed container service
- PostgreSQL: Multi-region with Citus or Aurora
- Redis Cluster: 6+ nodes
- Celery: 32-64 workers with priority queues
- Dedicated AI inference queue

**Cost Estimate**: $1,000-3,000/month

**Architecture Changes**:
- Microservice extraction (AI service, email service, scraping service)
- Event-driven architecture with message bus
- CQRS for read-heavy operations
- Elasticsearch for job search (replace direct DB queries)
- Dedicated vector database (Pinecone/Weaviate) for embeddings

### Phase 4: Enterprise Scale (100,000+ users)

**Timeline**: 18+ months

**Infrastructure**:
- Multi-region deployment
- Global CDN
- Database per tenant (enterprise customers)
- ML model serving infrastructure
- Data lake for analytics

**Cost Estimate**: $5,000-20,000/month

## Cost Optimization Strategies

### AI API Costs

AI APIs are typically the largest variable cost:

| Operation | Cost per Call | Monthly (1K users) |
|-----------|-------------|-------------------|
| GPT-4 Cover Letter | ~$0.10 | ~$500 |
| GPT-4 Resume Tailoring | ~$0.08 | ~$400 |
| Embedding Generation | ~$0.001 | ~$50 |
| Job Matching (batch) | ~$0.02 | ~$200 |

**Optimization Strategies**:

1. **Caching**: Cache AI responses for similar inputs
   ```python
   # Cache embeddings (they don't change for same input)
   @cache(ttl=86400)
   async def get_embedding(text: str) -> list[float]:
       return await openai.embeddings.create(input=text)
   ```

2. **Model Tiering**: Use cheaper models for simpler tasks
   - GPT-4 Turbo: Complex generation (cover letters, career advice)
   - GPT-3.5 Turbo: Simple tasks (summarization, classification)
   - Claude Haiku: Quick analysis, formatting

3. **Batch Processing**: Group AI operations
   ```python
   # Process all new job matches in batch (not per-user)
   @celery.task
   def batch_match_scoring(job_ids: list[str]):
       # Single embedding call for all jobs
       # Compare against all active user profiles
   ```

4. **Pre-computation**: Generate content during off-peak
   - Pre-generate common cover letter sections
   - Pre-compute job embeddings on ingestion
   - Cache company research for 24 hours

### Database Costs

| Optimization | Impact |
|-------------|--------|
| Connection pooling | Reduce connection overhead 80% |
| Query optimization | Reduce query time 50% |
| Proper indexing | Reduce scan time 90% |
| Read replicas | Distribute read load |
| Table partitioning | Faster queries on large tables |

### Caching Strategy

```
Request -> CDN (static) -> Application Cache (Redis) -> Database
                                    |
                                    v
                           Cache Layers:
                           L1: In-memory (process, 5min TTL)
                           L2: Redis (shared, 1hr TTL)
                           L3: Database (source of truth)
```

**Cache Hit Rate Targets**:
- User profiles: 95%+
- Job listings: 80%+
- Company data: 90%+
- Match scores: 85%+

### Infrastructure Cost Comparison

| Provider | 1K Users | 10K Users | 100K Users |
|----------|----------|-----------|------------|
| Railway | $80/mo | $300/mo | $1,500/mo |
| Render | $70/mo | $280/mo | $1,200/mo |
| Fly.io | $50/mo | $250/mo | $1,000/mo |
| AWS (self-managed) | $150/mo | $500/mo | $2,500/mo |
| Kubernetes | $200/mo | $600/mo | $2,000/mo |

*Excludes AI API costs*

## Performance Targets

| Metric | Target | Current |
|--------|--------|---------|
| API p50 latency | < 100ms | TBD |
| API p99 latency | < 500ms | TBD |
| AI generation time | < 10s | TBD |
| Job match scoring | < 2s per job | TBD |
| WebSocket message delivery | < 50ms | TBD |
| Frontend TTFB | < 200ms | TBD |
| Frontend LCP | < 2.5s | TBD |
| Database query p95 | < 50ms | TBD |

## Monitoring for Scale

### Key Metrics to Track

- **Request rate** (per endpoint)
- **Error rate** (5xx, 4xx)
- **Response time** (p50, p95, p99)
- **Database connections** (active, idle, waiting)
- **Redis memory usage** and hit rate
- **Queue depth** and processing time
- **AI API usage** and costs
- **Active WebSocket connections**
- **Celery worker utilization**

### Scaling Triggers

| Metric | Threshold | Action |
|--------|-----------|--------|
| CPU > 70% sustained | 5 minutes | Add instance |
| Memory > 80% | Immediate | Add instance or increase RAM |
| DB connections > 80% pool | Immediate | Add read replica |
| Queue depth > 1000 | 5 minutes | Add workers |
| API latency p95 > 1s | 10 minutes | Investigate and scale |
| Error rate > 1% | Immediate | Alert + investigate |

## Data Architecture for Scale

### Job Data Volume Projections

| Timeframe | Jobs Stored | Embeddings | Storage |
|-----------|-------------|------------|---------|
| Month 1 | 50,000 | 50,000 | 2 GB |
| Month 6 | 500,000 | 500,000 | 20 GB |
| Year 1 | 2,000,000 | 2,000,000 | 80 GB |
| Year 2 | 5,000,000 | 5,000,000 | 200 GB |

### Strategies for Large Datasets

1. **Archival**: Move expired jobs to cold storage after 90 days
2. **Partitioning**: Partition by date for efficient queries
3. **Vector DB migration**: Move embeddings to Pinecone/Weaviate at 1M+ vectors
4. **Search migration**: Move text search to Elasticsearch at 500K+ jobs
5. **Analytics separation**: Separate OLAP workloads from OLTP

## Queue Scaling Strategy

### Current (Single Worker)
```
All Tasks -> Redis -> 4 Workers (shared)
```

### Scaled (Priority Queues)
```
AI Tasks       -> Redis Queue 1 -> 8 AI Workers (GPU if needed)
Email Tasks    -> Redis Queue 2 -> 4 Email Workers
Scraping Tasks -> Redis Queue 3 -> 4 Scraping Workers
Analytics      -> Redis Queue 4 -> 2 Analytics Workers
Default        -> Redis Queue 5 -> 4 General Workers
```

### Worker Autoscaling Rules
```python
AUTOSCALING_RULES = {
    "ai_workers": {
        "min": 2,
        "max": 16,
        "scale_up_threshold": 10,  # queue depth
        "scale_down_threshold": 2,
        "cooldown_seconds": 300,
    },
    "email_workers": {
        "min": 1,
        "max": 8,
        "scale_up_threshold": 50,
        "scale_down_threshold": 5,
        "cooldown_seconds": 180,
    },
}
```
