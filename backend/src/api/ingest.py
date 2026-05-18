from fastapi import APIRouter, HTTPException, Header, UploadFile, File, Form
from pydantic import BaseModel
from config import get_settings
from arq import create_pool
from arq.connections import RedisSettings
import structlog
import os

router = APIRouter(tags=["ingest"])
logger = structlog.get_logger()
settings = get_settings()


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    tenant_id: str = Form(...),
    x_api_key: str = Header(...),
):
    if x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    content = await file.read()
    if len(content) > 50 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="File too large. Max 50MB.")

    os.makedirs("/tmp/ori_uploads", exist_ok=True)
    ext = os.path.splitext(file.filename)[1].lower()
    file_path = f"/tmp/ori_uploads/{tenant_id}_{file.filename}"

    with open(file_path, "wb") as f:
        f.write(content)

    pool = await create_pool(RedisSettings.from_dsn(settings.REDIS_URL))
    job = await pool.enqueue_job(
        "ingest_document_job",
        file_path=file_path,
        tenant_id=tenant_id,
        source_name=file.filename,
        firm_name="Your Company",
    )
    return {"job_id": job.job_id, "filename": file.filename, "status": "queued"}


class N8NIngestPayload(BaseModel):
    tenant_id: str
    source: str
    content: str
    source_name: str
    webhook_secret: str


@router.post("/n8n")
async def ingest_from_n8n(payload: N8NIngestPayload):
    if payload.webhook_secret != settings.N8N_WEBHOOK_SECRET:
        raise HTTPException(status_code=401, detail="Invalid webhook secret")

    from main import _graphiti

    if not _graphiti:
        raise HTTPException(status_code=503, detail="Knowledge graph not ready")

    episode_id = await _graphiti.add_episode(
        content=payload.content,
        source_name=f"{payload.source}::{payload.source_name}",
        tenant_id=payload.tenant_id,
    )
    return {"episode_id": episode_id, "status": "ingested"}
