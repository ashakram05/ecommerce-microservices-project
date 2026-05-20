from fastapi import FastAPI

from app.core.config import settings
from app.routes import health, notifications


app = FastAPI(
    title=settings.service_name,
    version=settings.version,
    description="Notification service for sending and tracking customer messages.",
)

app.include_router(health.router)
app.include_router(notifications.router, prefix="/api/notifications", tags=["notifications"])
