"""Graphiti temporal knowledge graph client.

PRIMARY BRAIN. All company knowledge lives here.
Temporal facts: every fact has valid_at/invalid_at — knowledge updates itself.
"""
from graphiti_core import Graphiti
from graphiti_core.llm_client import LLMConfig
from graphiti_core.llm_client.anthropic_client import AnthropicClient
from graphiti_core.embedder.openai import OpenAIEmbedder, OpenAIEmbedderConfig
from graphiti_core.nodes import EpisodeType
from datetime import datetime, timezone
from typing import Optional
import structlog

logger = structlog.get_logger()


class GraphitiClient:
    def __init__(self, neo4j_uri: str, neo4j_user: str, neo4j_password: str):
        from config import get_settings
        settings = get_settings()

        llm_client = AnthropicClient(
            config=LLMConfig(
                api_key=settings.ANTHROPIC_API_KEY,
                model="claude-haiku-4-5-20251001",
            )
        )

        embedder = OpenAIEmbedder(
            config=OpenAIEmbedderConfig(
                api_key=settings.GEMINI_API_KEY,
                base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
                embedding_model="text-embedding-004",
            )
        )

        self.graphiti = Graphiti(
            neo4j_uri,
            neo4j_user,
            neo4j_password,
            llm_client=llm_client,
            embedder=embedder,
        )
        self._initialized = False

    async def initialize(self):
        """Call ONCE at application startup.

        Builds Neo4j indices. NEVER prunes data here.
        """
        if not self._initialized:
            await self.graphiti.build_indices_and_constraints()
            self._initialized = True
            logger.info("graphiti.initialized")

    async def add_episode(
        self,
        content: str,
        source_name: str,
        tenant_id: str,
        source_type: EpisodeType = EpisodeType.text,
        valid_at: Optional[datetime] = None,
    ) -> str:
        """Ingest content into the knowledge graph. Returns episode UUID."""
        episode_name = f"{tenant_id}::{source_name}::{datetime.now(timezone.utc).isoformat()}"

        episode = await self.graphiti.add_episode(
            name=episode_name,
            episode_body=content,
            source=source_type,
            source_description=f"Ori | tenant:{tenant_id} | source:{source_name}",
            reference_time=valid_at or datetime.now(timezone.utc),
            group_id=tenant_id,
        )

        logger.info(
            "graphiti.episode_added",
            tenant=tenant_id,
            source=source_name,
            chars=len(content),
        )
        return str(episode.uuid)

    async def search(self, query: str, tenant_id: str, num_results: int = 10) -> list[dict]:
        """Hybrid search: semantic + graph traversal + temporal awareness."""
        results = await self.graphiti.search(
            query=query,
            num_results=num_results,
            group_ids=[tenant_id],
        )

        tenant_results = [
            {
                "fact": r.fact,
                "score": r.score,
                "valid_at": str(r.valid_at) if hasattr(r, "valid_at") else None,
                "source": getattr(r, "name", None),
            }
            for r in results
        ]

        logger.info(
            "graphiti.search",
            tenant=tenant_id,
            query=query[:100],
            results=len(tenant_results),
        )
        return tenant_results

    async def reset_tenant(self, tenant_id: str):
        """Delete all episodes for a tenant.

        ONLY call from explicit admin action. NEVER at startup.
        """
        logger.warning("graphiti.reset_tenant", tenant=tenant_id)
        async with self.graphiti.driver.session() as session:
            await session.run(
                "MATCH (e:Episodic) WHERE e.name STARTS WITH $prefix DETACH DELETE e",
                prefix=f"{tenant_id}::",
            )