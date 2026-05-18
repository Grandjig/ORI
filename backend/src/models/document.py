"""Document model. Phase 3: SQLModel ORM."""
from pydantic import BaseModel
from datetime import datetime
from uuid import UUID
from typing import Literal


class Document(BaseModel):
    """Document representation for Phase 1."""
    id: UUID | None = None
    tenant_id: UUID
    filename: str
    source: str
    file_size_bytes: int | None = None
    status: Literal["queued", "processing", "completed", "failed"] = "queued"
    episode_ids: list[str] = []
    error_message: str | None = None
    created_at: datetime | None = None
    completed_at: datetime | None = None
