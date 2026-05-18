"""Unified query pipeline: Graphiti + Mem0 + LLM synthesis."""
from core.graphiti_client import GraphitiClient
from core.mem0_client import recall
from core.litellm_client import synthesize_answer
import structlog

logger = structlog.get_logger()


async def query_brain(
    question: str,
    tenant_id: str,
    user_id: str,
    firm_name: str,
    graphiti: GraphitiClient,
    num_results: int = 10,
) -> str:
    # Search knowledge graph
    facts = await graphiti.search(
        question, tenant_id=tenant_id, num_results=num_results
    )

    # Get user memory context
    user_memory = await recall(user_id=user_id, query=question, tenant_id=tenant_id)

    # Enrich question with user context if available
    enriched_question = (
        f"[User context: {user_memory}]\n\nQuestion: {question}"
        if user_memory
        else question
    )

    # Synthesize answer
    return await synthesize_answer(
        question=enriched_question,
        context_facts=facts,
        tenant_id=tenant_id,
        firm_name=firm_name,
    )
