"""Main API v1 router that includes all sub-routers."""

from fastapi import APIRouter

from app.api.v1 import (
    auth,
    campaigns,
    cover_letters,
    dashboard,
    interviews,
    jobs,
    leads,
    resumes,
    users,
    webhooks,
)

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
api_router.include_router(resumes.router, prefix="/resumes", tags=["resumes"])
api_router.include_router(
    cover_letters.router, prefix="/cover-letters", tags=["cover-letters"]
)
api_router.include_router(leads.router, prefix="/leads", tags=["leads"])
api_router.include_router(campaigns.router, prefix="/campaigns", tags=["campaigns"])
api_router.include_router(
    interviews.router, prefix="/interviews", tags=["interviews"]
)
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
api_router.include_router(webhooks.router, prefix="/webhooks", tags=["webhooks"])
