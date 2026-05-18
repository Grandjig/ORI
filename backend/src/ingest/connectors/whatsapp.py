"""
WhatsApp Business API (Meta Cloud API) webhook handler.

Handles:
- Incoming text messages → ARQ job → Graphiti ingestion
- Voice notes → Whisper transcription → Graphiti ingestion
- WhatsApp chat exports (.txt via "Export Chat") → Docling → Graphiti

Setup requires Meta Business Verification (2-3 weeks in Nigeria).
For pilot: accept WhatsApp chat exports (.txt) as stopgap.
"""
import json
import structlog
import hashlib
import hmac
import os
import re

from fastapi import APIRouter, HTTPException, Query, Request, Response, status
from typing import Optional

logger = structlog.get_logger()

router = APIRouter(prefix="/webhook/whatsapp", tags=["whatsapp"])

_webhook_verify_token: Optional[str] = None


def set_verify_token(token: str):
    global _webhook_verify_token
    _webhook_verify_token = token


async def ensure_arq_pool():
    """Lazy import to avoid circular dependency."""
    from telegram.bot import get_arq_pool
    return await get_arq_pool()


# ── Webhook verification ─────────────────────────────────────────


@router.get("/")
async def whatsapp_webhook_verify(
    hub_mode: str = Query("", alias="hub.mode"),
    hub_verify_token: str = Query("", alias="hub.verify_token"),
    hub_challenge: str = Query("", alias="hub.challenge"),
):
    """
    WhatsApp Business API webhook verification.
    Meta sends a GET with hub.mode, hub.verify_token, hub.challenge (dot-separated).
    Query aliases required — FastAPI does not map dots to underscores automatically.
    """
    if hub_mode == "subscribe" and hub_verify_token == _webhook_verify_token:
        logger.info("whatsapp.webhook_verified")
        return Response(content=hub_challenge, media_type="text/plain")

    logger.warning("whatsapp.webhook_verify_failed", mode=hub_mode)
    raise HTTPException(status_code=403, detail="Verification failed")


# ── Incoming messages ────────────────────────────────────────────


@router.post("/")
async def whatsapp_webhook(request: Request):
    """
    Receive WhatsApp messages via Meta Cloud API webhook.

    Payload format (callback message):
    {
      "object": "whatsapp_business_account",
      "entry": [{
        "id": "WHATSAPP_BUSINESS_ACCOUNT_ID",
        "changes": [{
          "value": {
            "messaging_product": "whatsapp",
            "messages": [{
              "from": "2348012345678",
              "id": "wamid.XXX",
              "timestamp": "1234567890",
              "type": "text",
              "text": { "body": "Hello" }
            }]
          }
        }]
      }]
    }

    For voice notes, type = "audio" with an audio object containing the media ID.
    """
    from config import get_settings
    settings = get_settings()

    body = await request.body()
    signature = request.headers.get("X-Hub-Signature-256", "")

    # Meta signs with App Secret, not the API token — use WHATSAPP_APP_SECRET
    if settings.WHATSAPP_APP_SECRET and signature:
        expected_sig = "sha256=" + hmac.new(
            settings.WHATSAPP_APP_SECRET.encode(),
            body,
            hashlib.sha256,
        ).hexdigest()
        if not hmac.compare_digest(signature, expected_sig):
            logger.warning("whatsapp.signature_mismatch")
            raise HTTPException(status_code=401, detail="Invalid signature")

    data = json.loads(body.decode("utf-8") if isinstance(body, bytes) else body)
    logger.info("whatsapp.webhook_received", object=data.get("object"))

    for entry in data.get("entry", []):
        for change in entry.get("changes", []):
            value = change.get("value", {})
            for msg in value.get("messages", []):
                await _handle_whatsapp_message(msg)

    return Response(status_code=status.HTTP_200_OK)


async def _handle_whatsapp_message(msg: dict):
    """Route a WhatsApp message to the appropriate handler."""
    msg_type = msg.get("type", "unknown")
    from_number = msg.get("from", "unknown")
    msg_id = msg.get("id", "")
    timestamp = msg.get("timestamp", "")

    logger.info(
        "whatsapp.message_received",
        msg_type=msg_type,
        from_number=from_number,
        msg_id=msg_id[:12],
    )

    if msg_type == "text":
        text_body = msg.get("text", {}).get("body", "")
        if text_body:
            await _ingest_whatsapp_text(text_body, from_number, timestamp)

    elif msg_type == "audio":
        audio_id = msg.get("audio", {}).get("id", "")
        if audio_id:
            await _handle_whatsapp_voice_note(audio_id, from_number, timestamp)

    elif msg_type in ("document", "image", "video", "voice"):
        media_id = msg.get(msg_type, {}).get("id", "")
        mime_type = msg.get(msg_type, {}).get("mime_type", "")
        if media_id:
            pool = await ensure_arq_pool()
            await pool.enqueue_job(
                "ingest_whatsapp_media_job",
                media_id=media_id,
                mime_type=mime_type,
                from_number=from_number,
                timestamp=timestamp,
            )

    else:
        logger.info("whatsapp.unhandled_type", msg_type=msg_type)


async def _ingest_whatsapp_text(text: str, from_number: str, timestamp: str):
    """Ingest WhatsApp text message as a graphiti episode."""
    from main import _graphiti
    if not _graphiti:
        logger.error("whatsapp.graphiti_not_ready")
        return

    await _graphiti.add_episode(
        content=text,
        source_name=f"whatsapp::{from_number}",
        tenant_id="pilot_001",  # Phase 3: resolve by phone number
    )
    logger.info("whatsapp.text_ingested", from_number=from_number, chars=len(text))


async def _handle_whatsapp_voice_note(audio_id: str, from_number: str, timestamp: str):
    """Download and transcribe a WhatsApp voice note, then ingest."""
    pool = await ensure_arq_pool()
    await pool.enqueue_job(
        "ingest_whatsapp_voice_job",
        media_id=audio_id,
        from_number=from_number,
        timestamp=timestamp,
    )
    logger.info("whatsapp.voice_queued", audio_id=audio_id[:12], from_number=from_number)


async def download_whatsapp_media(media_id: str) -> tuple[str, str]:
    """
    Download media from WhatsApp Business API.
    Returns (file_path, mime_type).
    Requires WHATSAPP_API_TOKEN and WHATSAPP_PHONE_NUMBER_ID in settings.
    """
    import httpx
    from config import get_settings
    settings = get_settings()

    if not settings.WHATSAPP_API_TOKEN:
        raise ValueError("WHATSAPP_API_TOKEN not configured")

    async with httpx.AsyncClient() as client:
        media_resp = await client.get(
            f"https://graph.facebook.com/v21.0/{media_id}",
            headers={"Authorization": f"Bearer {settings.WHATSAPP_API_TOKEN}"},
        )
        media_resp.raise_for_status()
        media_data = media_resp.json()
        media_url = media_data.get("url")
        mime_type = media_data.get("mime_type", "audio/ogg")

        download_resp = await client.get(
            media_url,
            headers={"Authorization": f"Bearer {settings.WHATSAPP_API_TOKEN}"},
        )
        download_resp.raise_for_status()

    os.makedirs("/tmp/ori_whatsapp", exist_ok=True)
    ext = _mime_to_extension(mime_type)
    file_path = f"/tmp/ori_whatsapp/{media_id}{ext}"

    with open(file_path, "wb") as f:
        f.write(download_resp.content)

    return file_path, mime_type


def _mime_to_extension(mime_type: str) -> str:
    """Map MIME type to file extension."""
    mapping = {
        "audio/ogg": ".ogg",
        "audio/mp3": ".mp3",
        "audio/mpeg": ".mp3",
        "audio/wav": ".wav",
        "audio/mp4": ".m4a",
        "audio/x-m4a": ".m4a",
        "audio/flac": ".flac",
        "audio/opus": ".opus",
        "audio/webm": ".webm",
        "audio/amr": ".amr",
        "audio/voice": ".ogg",
        "image/jpeg": ".jpg",
        "image/png": ".png",
        "application/pdf": ".pdf",
    }
    return mapping.get(mime_type, ".bin")


# ── Chat export parser (pilot stopgap) ────────────────────────


def parse_whatsapp_chat_export(file_path: str) -> list[dict]:
    """
    Parse WhatsApp chat export (.txt).

    WhatsApp chat export format (varies by platform):
    [01/01/2025, 10:00:00 AM] John Doe: Hello!
    [01/01/2025, 10:01:00 AM] Jane Smith: Hi John!

    Returns list of dicts with: timestamp, sender, message
    """
    messages = []
    pattern = re.compile(
        r"\[(\d{1,2}/\d{1,2}/\d{2,4},\s*\d{1,2}:\d{2}(?::\d{2})?\s*(?:AM|PM)?)\]\s*"
        r"([^:]+?):\s*(.*)"
    )

    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            match = pattern.match(line)
            if match:
                timestamp, sender, message = match.groups()
                messages.append({
                    "timestamp": timestamp.strip(),
                    "sender": sender.strip(),
                    "message": message.strip(),
                })

    logger.info(
        "whatsapp.chat_parsed",
        file=file_path,
        message_count=len(messages),
    )
    return messages


async def ingest_whatsapp_chat_export(file_path: str, tenant_id: str = "pilot_001"):
    """Parse a WhatsApp chat export and ingest all messages into Graphiti."""
    from main import _graphiti
    if not _graphiti:
        raise RuntimeError("Knowledge graph not initialized")

    messages = parse_whatsapp_chat_export(file_path)

    chunk_size = 50
    for i in range(0, len(messages), chunk_size):
        chunk = messages[i : i + chunk_size]
        content = "\n".join(
            f"[{m['timestamp']}] {m['sender']}: {m['message']}"
            for m in chunk
        )
        await _graphiti.add_episode(
            content=content,
            source_name=f"whatsapp_chat_export_chunk_{i // chunk_size}",
            tenant_id=tenant_id,
        )

    logger.info(
        "whatsapp.chat_ingested",
        tenant=tenant_id,
        total_messages=len(messages),
        chunks=(len(messages) + chunk_size - 1) // chunk_size,
    )
    return {"status": "success", "message_count": len(messages)}