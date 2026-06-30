from celery import Celery
from app.core.config import get_settings

settings = get_settings()

celery_app = Celery(
    "douyin_analyzer",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Shanghai",
    enable_utc=True,
)

# 自动发现任务
celery_app.autodiscover_tasks(["app.tasks"])
