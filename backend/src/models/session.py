"""Telegram session model. Phase 3: SQLModel ORM."""
from pydantic import BaseModel
from datetime import datetime
from uuid import UUID
from typing import Any


class TelegramSession(BaseModel):
    """Telegram session representation for Phase 1."""
    chat_id: int
    tenant_id: UUID | None = None
    username: str | None = None
    last_active: datetime | None = None
    session_data: dict[str, Any] = {}
