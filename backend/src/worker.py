"""ARQ worker. Run: python -m arq src.worker.WorkerSettings"""
from arq.connections import RedisSettings
from core.graphiti_client import GraphitiClient
from ingest.jobs import (
    ingest_document_job,
    ingest_audio_job,
    ingest_whatsapp_voice_job,
    ingest_whatsapp_media_job,
)
from config import get_settings
import structlog

logger = structlog.get_logger()
settings = get_settings()


async def startup(ctx: dict):
    graphiti = GraphitiClient(
        neo4j_uri=settings.NEO4J_URI,
        neo4j_user=settings.NEO4J_USER,
        neo4j_password=settings.NEO4J_PASSWORD,
    )
    await graphiti.initialize()
    ctx["graphiti"] = graphiti
    logger.info("worker.startup_complete")


async def shutdown(ctx: dict):
    logger.info("worker.shutdown")


class WorkerSettings:
    functions = [
        ingest_document_job,
        ingest_audio_job,
        ingest_whatsapp_voice_job,
        ingest_whatsapp_media_job,
    ]
    on_startup = startup
    on_shutdown = shutdown
    redis_settings = RedisSettings.from_dsn(settings.REDIS_URL)
    max_jobs = 4
    job_timeout = 300
