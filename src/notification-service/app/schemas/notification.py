from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class NotificationCreate(BaseModel):
    recipient: EmailStr
    subject: str = Field(..., min_length=1, max_length=200)
    message: str = Field(..., min_length=1, max_length=2000)
    channel: str = Field(default="email", max_length=50)


class NotificationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    recipient: EmailStr
    subject: str
    message: str
    channel: str
    status: str
    created_at: datetime
