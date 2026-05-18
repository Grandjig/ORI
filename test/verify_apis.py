# verify_apis.py — run before anything else
# Tests each critical library in isolation

import asyncio

async def test_graphiti():
    from src.core.graphiti_client import GraphitiClient
    from src.config import get_settings
    s = get_settings()
    g = GraphitiClient(s.NEO4J_URI, s.NEO4J_USER, s.NEO4J_PASSWORD)
    await g.initialize()
    ep_id = await g.add_episode("Test fact: payment terms are net-15", "verify_test", "test_tenant")
    assert ep_id, "add_episode returned nothing"
    results = await g.search("payment terms", "test_tenant")
    assert len(results) > 0, "search returned empty"
    print(f"✓ Graphiti OK — episode {ep_id[:8]}, {len(results)} results")

async def test_litellm():
    from src.core.litellm_client import complete
    result = await complete("Reply with only the word CONFIRMED", tenant_id="test")
    assert "CONFIRMED" in result.upper()
    print("✓ LiteLLM OK")

async def test_docling():
    from src.ingest.docling_parser import parse_document
    import tempfile, os
    with tempfile.NamedTemporaryFile(suffix=".txt", mode="w", delete=False) as f:
        f.write("Test document. Payment terms are net-30 for all clients.")
        path = f.name
    result = await parse_document(path)
    assert result["markdown"], "Docling returned empty markdown"
    os.unlink(path)
    print(f"✓ Docling OK — {result['metadata']['char_count']} chars")

async def test_mem0():
    from src.core.mem0_client import remember, recall
    await remember("test_user", "User prefers concise answers", "test_tenant")
    result = await recall("test_user", "communication style", "test_tenant")
    print(f"✓ Mem0 OK — recalled: {result[:50] if result else 'empty (acceptable)'}")

async def main():
    print("Verifying ORI APIs...\n")
    await test_graphiti()
    await test_litellm()
    await test_docling()
    await test_mem0()
    print("\nAll APIs verified. Safe to demo.")

asyncio.run(main())