"""
faster-whisper audio transcription (MIT).
4x faster than openai-whisper, half the RAM. Same models.
Runs in thread pool — never blocks the event loop.
"""
import structlog
import asyncio
from pathlib import Path

logger = structlog.get_logger()

_model = None

SUPPORTED_AUDIO_EXTENSIONS = {
    ".ogg", ".mp3", ".wav", ".m4a", ".flac",
    ".opus", ".webm", ".amr", ".aac", ".wma",
}
MAX_AUDIO_FILE_MB = 50


def _get_model(model_name: str = "base"):
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel(model_name, device="cpu", compute_type="int8")
        logger.info("whisper.model_loaded", model=model_name, backend="faster-whisper")
    return _model


async def transcribe_audio(file_path: str, model_name: str = "base") -> dict:
    path = Path(file_path)

    if path.suffix.lower() not in SUPPORTED_AUDIO_EXTENSIONS:
        raise ValueError(f"Unsupported audio format: {path.suffix}")

    size_mb = path.stat().st_size / (1024 * 1024)
    if size_mb > MAX_AUDIO_FILE_MB:
        raise ValueError(f"Audio file too large: {size_mb:.1f}MB. Maximum: {MAX_AUDIO_FILE_MB}MB.")

    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(None, _run_whisper, file_path, model_name)

    logger.info(
        "whisper.transcribed",
        file=file_path,
        duration=result.get("duration_seconds"),
        language=result.get("language"),
        chars=len(result.get("text", "")),
    )
    return result


def _run_whisper(file_path: str, model_name: str) -> dict:
    model = _get_model(model_name)

    # faster-whisper returns a generator + info object, not a dict
    segments_generator, info = model.transcribe(file_path)

    # Must fully consume the generator here (lazy — won't work across threads)
    segments = []
    full_text = []
    for seg in segments_generator:
        segments.append({
            "start": seg.start,
            "end": seg.end,
            "text": seg.text.strip(),
        })
        full_text.append(seg.text.strip())

    return {
        "text": " ".join(full_text),
        "language": info.language,
        "segments": segments,
        "duration_seconds": info.duration,
    }