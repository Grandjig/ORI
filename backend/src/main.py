"""FastAPI entrypoint. Manages lifecycle."""
from fastapi import FastAPI, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from telegram import Update
from telegram.ext import Application
from core.graphiti_client import GraphitiClient
from telegram.bot import build_application, set_graphiti
from api import health, ingest, query, tenants
from ingest.connectors.whatsapp import router as whatsapp_router
from ingest.connectors.whatsapp import set_verify_token
from ingest.connectors.meetings import router as meetings_router
from config import get_settings
import structlog

logger = structlog.get_logger()
settings = get_settings()

_telegram_app: Application | None = None
_graphiti: GraphitiClient | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _telegram_app, _graphiti

    # Initialize Graphiti
    _graphiti = GraphitiClient(
        neo4j_uri=settings.NEO4J_URI,
        neo4j_user=settings.NEO4J_USER,
        neo4j_password=settings.NEO4J_PASSWORD,
    )
    await _graphiti.initialize()
    set_graphiti(_graphiti)

    # Initialize Telegram bot
    if settings.TELEGRAM_BOT_TOKEN:
        _telegram_app = build_application()
        await _telegram_app.initialize()

        if settings.TELEGRAM_WEBHOOK_URL:
            await _telegram_app.bot.set_webhook(
                url=f"{settings.TELEGRAM_WEBHOOK_URL}/webhook/telegram",
                allowed_updates=["message", "callback_query"],
            )
            logger.info("telegram.webhook_active")
        else:
            await _telegram_app.start()
            await _telegram_app.updater.start_polling()
            logger.info("telegram.polling_active")

    # Set WhatsApp webhook verify token
    if settings.WHATSAPP_WEBHOOK_VERIFY_TOKEN:
        set_verify_token(settings.WHATSAPP_WEBHOOK_VERIFY_TOKEN)
        logger.info("whatsapp.webhook_verify_configured")

    logger.info("ori.startup_complete")
    yield

    # Shutdown
    if _telegram_app:
        if _telegram_app.updater and _telegram_app.updater.running:
            await _telegram_app.updater.stop()
        await _telegram_app.stop()
        await _telegram_app.shutdown()


app = FastAPI(title="Ori", version="0.2.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/health")
app.include_router(ingest.router, prefix="/api/v1/ingest")
app.include_router(query.router, prefix="/api/v1/query")
app.include_router(tenants.router, prefix="/api/v1/tenants")

# Ambient ingestion webhooks
app.include_router(whatsapp_router)
app.include_router(meetings_router)


@app.post("/webhook/telegram")
async def telegram_webhook(request: Request):
    if not _telegram_app:
        return Response(status_code=status.HTTP_503_SERVICE_UNAVAILABLE)
    data = await request.json()
    update = Update.de_json(data, _telegram_app.bot)
    await _telegram_app.process_update(update)
    return Response(status_code=status.HTTP_200_OK)


@app.get("/")
async def root():
    return {"app": "Ori", "version": "0.2.0", "status": "operational"}
