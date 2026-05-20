from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, EmailStr, Field


class Notification(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    recipient: EmailStr
    subject: str
    message: str
    channel: str = "email"
    status: str = "sent"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
