from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Literal


class Settings(BaseSettings):
    APP_ENV: Literal["development", "production", "test"] = "development"
    DEBUG: bool = False
    API_SECRET_KEY: str = "change_me_in_production"

    DEEPSEEK_API_KEY: str | None = None
    ANTHROPIC_API_KEY: str | None = None
    GEMINI_API_KEY: str | None = None
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    PRIMARY_MODEL: str = "deepseek/deepseek-chat"
    REASONING_MODEL: str = "claude-sonnet-4-20250514"
    FAST_MODEL: str = "gemini/gemini-2.0-flash"
    LOCAL_MODEL: str = "ollama/qwen2.5:32b"

    TELEGRAM_BOT_TOKEN: str = ""
    TELEGRAM_WEBHOOK_URL: str | None = None

    DATABASE_URL: str = "postgresql://ori:ori_pg_password@localhost:5432/ori_main"
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "ori_neo4j_password"
    QDRANT_URL: str = "http://localhost:6333"
    REDIS_URL: str = "redis://localhost:6379"

    MEM0_API_KEY: str | None = None

    OPENAI_API_KEY: str | None = None

    LANGFUSE_PUBLIC_KEY: str | None = None
    LANGFUSE_SECRET_KEY: str | None = None
    LANGFUSE_HOST: str = "http://localhost:3001"

    N8N_WEBHOOK_SECRET: str = "change_me"

    # WhatsApp Business API
    WHATSAPP_API_TOKEN: str = ""
    WHATSAPP_PHONE_NUMBER_ID: str = ""
    WHATSAPP_WEBHOOK_VERIFY_TOKEN: str = "change_me_whatsapp_verify"
    WHATSAPP_BUSINESS_ACCOUNT_ID: str = ""
    WHATSAPP_APP_SECRET: str = ""

    # Recall.ai
    RECALLAI_API_KEY: str = ""
    RECALLAI_WEBHOOK_SECRET: str = "change_me_recallai"

    # Whisper
    WHISPER_MODEL: str = "base"  # tiny/base/small/medium/large

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
