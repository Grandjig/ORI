"""Tenant model. Phase 3: SQLModel ORM."""
from pydantic import BaseModel
from datetime import datetime
from uuid import UUID


class Tenant(BaseModel):
    """Tenant representation for Phase 1."""
    id: UUID | None = None
    name: str
    slug: str
    api_key: str | None = None
    telegram_chat_ids: list[int] = []
    created_at: datetime | None = None
    updated_at: datetime | None = None
