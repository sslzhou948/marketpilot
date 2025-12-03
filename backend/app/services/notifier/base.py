from abc import ABC, abstractmethod
from pydantic import BaseModel
from typing import Optional

class NotificationMessage(BaseModel):
    title: str
    summary: str
    severity: str = "medium"  # low, medium, high
    link: Optional[str] = None

class BaseNotifier(ABC):
    @abstractmethod
    async def send(self, message: NotificationMessage):
        pass
