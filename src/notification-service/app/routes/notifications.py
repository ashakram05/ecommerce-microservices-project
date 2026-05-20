from fastapi import APIRouter, status

from app.models.notification import Notification
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.storage import notifications_by_id


router = APIRouter()


@router.post("/send", response_model=NotificationResponse, status_code=status.HTTP_201_CREATED)
def send_notification(payload: NotificationCreate) -> Notification:
    notification = Notification(**payload.model_dump(), status="sent")
    notifications_by_id[notification.id] = notification
    return notification


@router.get("", response_model=list[NotificationResponse])
def get_notifications() -> list[Notification]:
    return list(notifications_by_id.values())
