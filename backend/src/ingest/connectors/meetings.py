"""
Recall.ai meeting bot integration.

Receives webhooks from Recall.ai when meetings end.
Provides full transcripts with speaker labels and timestamps.

Recall.ai sends a bot that joins as a participant in:
- Zoom
- Google Meet
- Microsoft Teams
- Webex

Webhook payload includes:
- Full transcript with speaker labels ("Tunde: we agreed on 30-day payment term")
- Meeting metadata (title, platform, duration, participant list)
"""
import structlog
import hashlib
import hmac
import json

from fastapi import APIRouter, HTTPException, Request, Response, status

logger = structlog.get_logger()

router = APIRouter(prefix="/webhook/meetings", tags=["meetings"])


def _verify_recallai_signature(payload: bytes, signature: str, secret: str) -> bool:
    """Verify Recall.ai webhook signature using HMAC-SHA256."""
    if not secret:
        return True  # Skip verification if no secret configured
    expected = "sha256=" + hmac.new(
        secret.encode(), payload, hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(signature, expected)


@router.post("/recallai")
async def recallai_webhook(request: Request):
    """
    Receive meeting transcripts from Recall.ai.

    Expected payload shape:
    {
      "type": "meeting.ended",  # or "transcript.ready", "bot.join", etc.
      "data": {
        "bot_id": "bot_xxx",
        "meeting_id": "meeting_xxx",
        "meeting_title": "Client Call - Zenith Bank Deal",
        "platform": "zoom" | "google_meet" | "microsoft_teams" | "webex",
        "duration_seconds": 3600,
        "participants": [
          {"name": "Tunde Balogun", "email": "tunde@firm.com"},
          {"name": "Client Representative", "email": "client@example.com"}
        ],
        "transcript": [
          {
            "speaker": "Tunde Balogun",
            "start": 0.0,
            "end": 4.5,
            "text": "Good morning everyone, thank you for joining."
          },
          {
            "speaker": "Client Representative",
            "start": 5.0,
            "end": 12.0,
            "text": "Thanks Tunde. We've reviewed the proposal and we're ready to move forward."
          }
        ],
        "full_transcript_text": "Tunde Balogun: Good morning everyone...",
        "occurred_at": "2025-06-01T14:30:00Z"
      }
    }
    """
    from config import get_settings
    settings = get_settings()

    # Verify signature
    signature = request.headers.get("X-Recall-Signature", "")
    body = await request.body()

    if not _verify_recallai_signature(body, signature, settings.RECALLAI_WEBHOOK_SECRET):
        logger.warning("recallai.signature_mismatch")
        raise HTTPException(status_code=401, detail="Invalid signature")

    data = await request.json()
    event_type = data.get("type", "unknown")
    event_data = data.get("data", {})

    logger.info(
        "recallai.webhook_received",
        event_type=event_type,
        meeting_title=event_data.get("meeting_title", "untitled"),
        platform=event_data.get("platform", "unknown"),
    )

    if event_type in ("meeting.ended", "transcript.ready"):
        await _ingest_meeting_transcript(event_data)

    return Response(status_code=status.HTTP_200_OK)


async def _ingest_meeting_transcript(data: dict):
    """Ingest a meeting transcript into Graphiti."""
    from main import _graphiti
    if not _graphiti:
        logger.error("recallai.graphiti_not_ready")
        return

    meeting_title = data.get("meeting_title", "Untitled Meeting")
    platform = data.get("platform", "unknown")
    transcript_segments = data.get("transcript", [])
    full_text = data.get("full_transcript_text", "")
    participants = data.get("participants", [])

    if not full_text and not transcript_segments:
        logger.warning("recallai.empty_transcript", meeting_title=meeting_title)
        return

    # Build enriched content with speaker labels
    if not full_text and transcript_segments:
        full_text = "\n".join(
            f"{seg.get('speaker', 'Unknown')}: {seg.get('text', '')}"
            for seg in transcript_segments
        )

    # Add meeting metadata as context
    participant_names = ", ".join(p.get("name", "Unknown") for p in participants) if participants else "Unknown"
    enriched_content = (
        f"Meeting: {meeting_title}\n"
        f"Platform: {platform}\n"
        f"Participants: {participant_names}\n\n"
        f"Transcript:\n{full_text}"
    )

    await _graphiti.add_episode(
        content=enriched_content,
        source_name=f"meeting::{platform}::{meeting_title}",
        tenant_id="pilot_001",  # Phase 3: resolve by meeting participants
    )

    logger.info(
        "recallai.transcript_ingested",
        meeting=meeting_title,
        platform=platform,
        segment_count=len(transcript_segments),
        chars=len(enriched_content),
    )


@router.get("/health")
async def recallai_health():
    """Health check for Recall.ai integration."""
    return {
        "service": "recallai",
        "status": "configured",
    }
