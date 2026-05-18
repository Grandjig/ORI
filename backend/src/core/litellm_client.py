"""LiteLLM wrapper. ALL LLM calls go through here.

Handles: retry, fallback, cost tracking, Langfuse tracing.
"""
import litellm
from litellm import acompletion
import structlog
import os

logger = structlog.get_logger()

# Import settings lazily to avoid circular imports
_settings = None


def _get_settings():
    global _settings
    if _settings is None:
        from config import get_settings
        _settings = get_settings()
        
        # Configure LiteLLM callbacks
        litellm.success_callback = ["langfuse"]
        litellm.failure_callback = ["langfuse"]
        
        # Set API keys
        if _settings.ANTHROPIC_API_KEY:
            litellm.anthropic_key = _settings.ANTHROPIC_API_KEY
        if _settings.DEEPSEEK_API_KEY:
            os.environ["DEEPSEEK_API_KEY"] = _settings.DEEPSEEK_API_KEY
        if _settings.GEMINI_API_KEY:
            os.environ["GEMINI_API_KEY"] = _settings.GEMINI_API_KEY
    return _settings


async def complete(
    prompt: str,
    system: str | None = None,
    model: str | None = None,
    temperature: float = 0.1,
    max_tokens: int = 2048,
    tenant_id: str = "unknown",
) -> str:
    settings = _get_settings()
    target_model = model or settings.PRIMARY_MODEL
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    try:
        response = await acompletion(
            model=target_model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            metadata={"tenant_id": tenant_id, "trace_name": "ori_completion"},
            fallbacks=[
                settings.PRIMARY_MODEL,
                settings.REASONING_MODEL,
                settings.FAST_MODEL,
            ],
            num_retries=2,
        )
        return response.choices[0].message.content
    except Exception as e:
        logger.error("litellm.failed", error=str(e), model=target_model)
        raise


async def synthesize_answer(
    question: str,
    context_facts: list[dict],
    tenant_id: str,
    firm_name: str = "your company",
) -> str:
    settings = _get_settings()
    
    if not context_facts:
        return (
            "I don't have information about that yet. "
            "Upload relevant documents to teach me."
        )

    facts_text = "\n".join(
        [
            f"- {f['fact']}" + (f" (as of {f['valid_at']})" if f.get("valid_at") else "")
            for f in context_facts[:8]
        ]
    )

    system = f"""You are Ori, the AI Company Brain for {firm_name}.
You have deep knowledge of how this company operates — procedures, precedents, clients, institutional know-how.
Answer questions directly and concisely based on the company's actual knowledge.
Do not hallucinate. If context doesn't contain the answer, say so clearly.
Format for Telegram: use *bold* for emphasis, no markdown headers."""

    prompt = f"""Question: {question}

Relevant knowledge from the company brain:
{facts_text}

Answer based strictly on the above:"""

    return await complete(
        prompt=prompt,
        system=system,
        model=settings.REASONING_MODEL,
        temperature=0.1,
        tenant_id=tenant_id,
    )
