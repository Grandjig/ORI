"""Telegram bot handlers.

/start — welcome
/query <question> — query the Company Brain
/status — system status
Plain text → treated as query
File upload → queued for ingestion
"""
from telegram import Update, Document
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
from telegram.constants import ParseMode
from core.graphiti_client import GraphitiClient
from core.search import query_brain
from config import get_settings
from arq import create_pool
from arq.connections import RedisSettings
import structlog
import os

logger = structlog.get_logger()
settings = get_settings()

_graphiti: GraphitiClient | None = None
_arq_pool = None


def set_graphiti(g: GraphitiClient):
    global _graphiti
    _graphiti = g


async def get_arq_pool():
    global _arq_pool
    if _arq_pool is None:
        _arq_pool = await create_pool(RedisSettings.from_dsn(settings.REDIS_URL))
    return _arq_pool


def resolve_tenant(chat_id: int) -> dict:
    """MVP: single tenant. Phase 3: DB lookup by chat_id."""
    return {
        "tenant_id": "pilot_001",
        "firm_name": "Your Company",
        "authorized": True,
    }


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tenant = resolve_tenant(update.effective_chat.id)
    text = (
        f"*Ori — Company Brain* 🧠\n\n"
        f"I'm the institutional memory for *{tenant['firm_name']}*.\n\n"
        f"*Ask me anything:*\n"
        f"• `/query What is our standard NDA terms?`\n"
        f"• `/query How do we handle client onboarding?`\n"
        f"• `/query What is our refund policy?`\n\n"
        f"*Or upload a document* (PDF/DOCX/PPTX) and I'll learn from it.\n"
        f"Use `/status` to check system health."
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)


async def query_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "Usage: `/query What is our standard contract term?`",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    question = " ".join(context.args)
    tenant = resolve_tenant(update.effective_chat.id)
    user_id = str(update.effective_user.id)

    msg = await update.message.reply_text("🔍 Searching company knowledge base...")

    try:
        answer = await query_brain(
            question=question,
            tenant_id=tenant["tenant_id"],
            user_id=user_id,
            firm_name=tenant["firm_name"],
            graphiti=_graphiti,
        )
        await msg.edit_text(answer, parse_mode=ParseMode.MARKDOWN)
    except Exception as e:
        logger.error("telegram.query_failed", error=str(e))
        await msg.edit_text("Search failed. Please try again.")


async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.args = update.message.text.split()
    await query_command(update, context)


async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    document: Document = update.message.document
    tenant = resolve_tenant(update.effective_chat.id)

    if document.file_size and document.file_size > 20 * 1024 * 1024:
        await update.message.reply_text(
            "File exceeds Telegram's 20MB limit. "
            "Please upload via the web dashboard instead."
        )
        return

    ALLOWED = {".pdf", ".docx", ".pptx", ".xlsx", ".txt"}
    ext = os.path.splitext(document.file_name)[1].lower()
    if ext not in ALLOWED:
        await update.message.reply_text(
            f"Unsupported type `{ext}`. Supported: {', '.join(ALLOWED)}",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    msg = await update.message.reply_text(
        f"📄 *{document.file_name}* received. Queuing ingestion...",
        parse_mode=ParseMode.MARKDOWN,
    )

    try:
        os.makedirs("/tmp/ori_uploads", exist_ok=True)
        file_path = f"/tmp/ori_uploads/{tenant['tenant_id']}_{document.file_id}{ext}"
        tg_file = await context.bot.get_file(document.file_id)
        await tg_file.download_to_drive(file_path)

        pool = await get_arq_pool()
        job = await pool.enqueue_job(
            "ingest_document_job",
            file_path=file_path,
            tenant_id=tenant["tenant_id"],
            source_name=document.file_name,
            firm_name=tenant["firm_name"],
        )

        await msg.edit_text(
            f"✅ *{document.file_name}* queued (job `{job.job_id[:8]}`).\n"
            "I'll learn from it shortly.",
            parse_mode=ParseMode.MARKDOWN,
        )
    except Exception as e:
        logger.error("telegram.document_failed", error=str(e))
        await msg.edit_text("Failed to queue document. Please try again.")


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "*Ori Status:* Operational ✅\nUse `/query <question>` to search.",
        parse_mode=ParseMode.MARKDOWN,
    )


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.error("telegram.error", error=str(context.error))


def build_application() -> Application:
    app = Application.builder().token(settings.TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("query", query_command))
    app.add_handler(CommandHandler("status", status_command))
    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_message)
    )
    app.add_error_handler(error_handler)
    return app
