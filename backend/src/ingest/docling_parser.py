"""Docling document parser (IBM, MIT).

Handles: PDF, DOCX, PPTX, XLSX, HTML, TXT.
Runs in thread pool — never blocks the event loop.
"""
from docling.document_converter import DocumentConverter
from docling.datamodel.base_models import ConversionStatus
import structlog
import asyncio
from pathlib import Path

logger = structlog.get_logger()

_converter: DocumentConverter | None = None


def get_converter() -> DocumentConverter:
    global _converter
    if _converter is None:
        _converter = DocumentConverter()
    return _converter


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".pptx", ".xlsx", ".html", ".txt", ".md"}
MAX_FILE_SIZE_MB = 20


async def parse_document(file_path: str) -> dict:
    path = Path(file_path)

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type: {path.suffix}")

    size_mb = path.stat().st_size / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        raise ValueError(
            f"File too large: {size_mb:.1f}MB. Maximum: {MAX_FILE_SIZE_MB}MB."
        )

    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, _run_docling, file_path)


def _run_docling(file_path: str) -> dict:
    converter = get_converter()
    result = converter.convert(file_path)

    if result.status != ConversionStatus.SUCCESS:
        raise ValueError(f"Docling failed: {result.status}")

    doc = result.document
    markdown = doc.export_to_markdown()
    page_count = len(doc.pages) if hasattr(doc, "pages") else None
    title = doc.title if hasattr(doc, "title") else Path(file_path).stem

    logger.info(
        "docling.parsed", file=file_path, chars=len(markdown), pages=page_count
    )
    return {
        "markdown": markdown,
        "metadata": {
            "title": title,
            "page_count": page_count,
            "char_count": len(markdown),
        },
    }
