"""Mem0 memory layer. Per-user stateful memory across conversations.

Self-hosted on existing Qdrant — no extra server.
"""
from mem0 import Memory
import structlog

logger = structlog.get_logger()

_mem0_instance: Memory | None = None
_config_initialized = False


def _get_mem0_config():
    from config import get_settings
    settings = get_settings()
    return {
        "vector_store": {
            "provider": "qdrant",
            "config": {
                "url": settings.QDRANT_URL,
                "collection_name": "ori_mem0",
            },
        },
        "llm": {
            "provider": "litellm",
            "config": {"model": settings.FAST_MODEL},
        },
        "embedder": {
            "provider": "litellm",
            "config": {"model": "text-embedding-3-small"},
        },
    }


def get_mem0() -> Memory:
    global _mem0_instance
    if _mem0_instance is None:
        config = _get_mem0_config()
        _mem0_instance = Memory.from_config(config)  # verify API against installed version
        logger.info("mem0.initialized")
    return _mem0_instance


async def remember(user_id: str, content: str, tenant_id: str) -> None:
    mem0 = get_mem0()
    mem0.add(content, user_id=f"{tenant_id}::{user_id}")  # verify API against installed version


async def recall(user_id: str, query: str, tenant_id: str) -> str:
    mem0 = get_mem0()
    results = mem0.search(
        query, user_id=f"{tenant_id}::{user_id}"
    )  # verify API against installed version
    if not results:
        return ""
    return "\n".join([r["memory"] for r in results[:3]])
