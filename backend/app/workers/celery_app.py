"""Celery application configuration."""

from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "career_copilot",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=300,
    task_soft_time_limit=240,
    worker_max_tasks_per_child=100,
    worker_prefetch_multiplier=1,
    task_acks_late=True,
    task_reject_on_worker_lost=True,
    beat_schedule={
        "scrape-jobs-daily": {
            "task": "app.workers.tasks.scrape_jobs_task",
            "schedule": 86400.0,  # Every 24 hours
        },
        "process-campaign-emails": {
            "task": "app.workers.tasks.send_campaign_email_task",
            "schedule": 300.0,  # Every 5 minutes
        },
    },
)

celery_app.autodiscover_tasks(["app.workers"])
