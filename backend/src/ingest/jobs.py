"""ARQ background jobs. All ingestion runs here."""
from ingest.docling_parser import parse_document
from ingest.audio_processor import transcribe_audio
from core.graphiti_client import GraphitiClient
import structlog
import os

logger = structlog.get_logger()


async def ingest_document_job(
    ctx: dict,
    file_path: str,
    tenant_id: str,
    source_name: str,
    firm_name: str,
) -> dict:
    graphiti: GraphitiClient = ctx["graphiti"]

    try:
        parsed = await parse_document(file_path)
        markdown = parsed["markdown"]
        chunks = _chunk_text(markdown, chunk_size=4000, overlap=200)
        episode_ids = []

        for i, chunk in enumerate(chunks):
            episode_id = await graphiti.add_episode(
                content=chunk,
                source_name=f"{source_name}_chunk_{i}",
                tenant_id=tenant_id,
            )
            episode_ids.append(episode_id)

        # Clean up temp file
        if os.path.exists(file_path) and "/tmp/" in file_path:
            os.remove(file_path)

        logger.info(
            "jobs.ingest_complete",
            tenant=tenant_id,
            source=source_name,
            chunks=len(chunks),
        )
        return {
            "status": "success",
            "episode_ids": episode_ids,
            "chunks": len(chunks),
        }

    except Exception as e:
        logger.error("jobs.ingest_failed", tenant=tenant_id, error=str(e))
        raise


async def ingest_audio_job(
    ctx: dict,
    file_path: str,
    tenant_id: str,
    source_name: str,
    firm_name: str,
    model_name: str = "base",
) -> dict:
    """
    Transcribe an audio file with Whisper and ingest into Graphiti.

    Used for: uploaded audio files, recorded phone calls, general audio ingestion.
    """
    graphiti: GraphitiClient = ctx["graphiti"]

    try:
        result = await transcribe_audio(file_path, model_name=model_name)
        text = result["text"]

        if not text:
            logger.warning("jobs.audio_empty", source=source_name)
            return {"status": "skipped", "reason": "No speech detected"}

        # Build enriched content with transcript metadata
        enriched = (
            f"Audio Transcript — {source_name}\n"
            f"Duration: {result.get('duration_seconds', 0):.1f}s\n"
            f"Language: {result.get('language', 'unknown')}\n\n"
            f"{text}"
        )

        episode_id = await graphiti.add_episode(
            content=enriched,
            source_name=f"audio::{source_name}",
            tenant_id=tenant_id,
        )

        if os.path.exists(file_path) and "/tmp/" in file_path:
            os.remove(file_path)

        logger.info(
            "jobs.audio_ingested",
            tenant=tenant_id,
            source=source_name,
            duration_s=result.get("duration_seconds", 0),
        )
        return {
            "status": "success",
            "episode_id": episode_id,
            "duration_seconds": result.get("duration_seconds", 0),
            "language": result.get("language", "unknown"),
        }

    except Exception as e:
        logger.error("jobs.audio_failed", tenant=tenant_id, error=str(e))
        raise


async def ingest_whatsapp_voice_job(
    ctx: dict,
    media_id: str,
    from_number: str,
    timestamp: str,
    model_name: str = "base",
) -> dict:
    """
    Download a WhatsApp voice note, transcribe with Whisper, and ingest.
    """
    from ingest.connectors.whatsapp import download_whatsapp_media
    graphiti: GraphitiClient = ctx["graphiti"]

    try:
        # Download the voice note from WhatsApp CDN
        file_path, mime_type = await download_whatsapp_media(media_id)

        # Transcribe
        result = await transcribe_audio(file_path, model_name=model_name)
        text = result["text"]

        if not text:
            logger.warning("jobs.whatsapp_voice_empty", from_number=from_number)
            return {"status": "skipped", "reason": "No speech detected"}

        # Build enriched content
        enriched = (
            f"WhatsApp Voice Note — from: {from_number} at: {timestamp}\n"
            f"Duration: {result.get('duration_seconds', 0):.1f}s\n"
            f"Language: {result.get('language', 'unknown')}\n\n"
            f"Transcription:\n{text}"
        )

        episode_id = await graphiti.add_episode(
            content=enriched,
            source_name=f"whatsapp_voice::{from_number}::{media_id[:8]}",
            tenant_id="pilot_001",  # Phase 3: resolve by phone number
        )

        # Cleanup
        if os.path.exists(file_path):
            os.remove(file_path)

        logger.info(
            "jobs.whatsapp_voice_ingested",
            from_number=from_number,
            duration_s=result.get("duration_seconds", 0),
        )
        return {
            "status": "success",
            "episode_id": episode_id,
            "duration_seconds": result.get("duration_seconds", 0),
        }

    except Exception as e:
        logger.error("jobs.whatsapp_voice_failed", from_number=from_number, error=str(e))
        raise


async def ingest_whatsapp_media_job(
    ctx: dict,
    media_id: str,
    mime_type: str,
    from_number: str,
    timestamp: str,
) -> dict:
    """
    Download and ingest a WhatsApp media file (document/image/video).
    Documents are parsed with Docling. Images/videos are logged as metadata.
    """
    from ingest.connectors.whatsapp import download_whatsapp_media
    graphiti: GraphitiClient = ctx["graphiti"]

    try:
        file_path, actual_mime = await download_whatsapp_media(media_id)

        if mime_type.startswith("application/") or mime_type.startswith("text/"):
            # Parse documents with Docling
            parsed = await parse_document(file_path)
            episode_id = await graphiti.add_episode(
                content=parsed["markdown"],
                source_name=f"whatsapp_doc::{from_number}",
                tenant_id="pilot_001",
            )
        else:
            # Images/videos: store metadata
            episode_id = await graphiti.add_episode(
                content=f"WhatsApp media received from {from_number} at {timestamp}. Type: {mime_type}. Media ID: {media_id[:12]}",
                source_name=f"whatsapp_media::{from_number}",
                tenant_id="pilot_001",
            )

        if os.path.exists(file_path):
            os.remove(file_path)

        return {"status": "success", "episode_id": episode_id}

    except Exception as e:
        logger.error("jobs.whatsapp_media_failed", from_number=from_number, error=str(e))
        raise


def _chunk_text(text: str, chunk_size: int = 4000, overlap: int = 200) -> list[str]:
    paragraphs = text.split("\n\n")
    chunks, current, current_len = [], [], 0

    for para in paragraphs:
        if current_len + len(para) > chunk_size and current:
            chunks.append("\n\n".join(current))
            current = [current[-1]] if overlap > 0 else []
            current_len = len(current[0]) if current else 0
        current.append(para)
        current_len += len(para)

    if current:
        chunks.append("\n\n".join(current))
    return chunks if chunks else [text]
