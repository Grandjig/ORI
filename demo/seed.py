"""Load sample knowledge before first demo.

Run: cd backend && uv run python ../demo/seed.py
Test: /query What is our standard contract payment terms?
"""
import asyncio
import sys

sys.path.insert(0, "src")

from core.graphiti_client import GraphitiClient
from config import get_settings

settings = get_settings()

SAMPLE_KNOWLEDGE = [
    {
        "source": "SOP_Payment_Terms",
        "content": """
Payment Terms Policy — Standard

Invoice payment terms: net-15 for corporate clients, net-7 for retainer clients, net-30 for NGOs and government.
Late payment: 2% monthly interest after 30 days overdue.
Accepted methods: bank transfer (preferred), Paystack, USDT with senior approval.
Outstanding invoices above 5M Naira require partner notification within 48 hours.
Collections escalation: reminder day 30, partner call day 45, work suspension day 60, formal demand day 75.
We do not commence new work for clients with invoices overdue beyond 45 days.
""",
    },
    {
        "source": "SOP_Client_Onboarding",
        "content": """
Client Onboarding — Standard Protocol

Step 1: KYC verification (CAC documents, BVN, directors IDs). 3-5 business days.
Step 2: Conflict of interest check. 24 hours.
Step 3: Engagement letter signed and 50% retainer received before work commences.
Step 4: Assign lead and junior. Brief within 48 hours.
Step 5: Create client folder: Contracts, Correspondence, Research, Billing.

We do NOT commence work without a signed engagement letter under any circumstances.
Retainer rates 2025: Junior 35k/hr, Senior 75k/hr, Partner 150k/hr, Senior Partner 250k/hr.
""",
    },
    {
        "source": "SOP_Contract_Standards",
        "content": """
Standard Contract Terms

Force majeure: covers acts of God, government actions, pandemic, civil unrest, power outages over 72 hours.
Notification requirement: 5 business days from triggering event.
Relief limited to suspension, not termination, unless event exceeds 90 days.
Post-2021 contracts must include specific pandemic and government-mandated closure language.

Governing law: Federal Republic of Nigeria, Lagos State courts.
Dispute resolution: negotiation 30 days, mediation 60 days, arbitration thereafter.
All contracts denominated in Naira per CBN regulations. USD billing not permitted.
""",
    },
    {
        "source": "SOP_Confidentiality",
        "content": """
Confidentiality and Data Policy

All client information is strictly confidential. No disclosure to third parties without written consent.
Staff must sign NDA on joining. NDA survives termination by 5 years.
Client documents stored only on company-approved platforms. No personal devices.
Data retention: active client files kept indefinitely. Closed matters archived 7 years then destroyed.
Breach of confidentiality is grounds for immediate termination and legal action.
""",
    },
]


async def seed():
    graphiti = GraphitiClient(
        neo4j_uri=settings.NEO4J_URI,
        neo4j_user=settings.NEO4J_USER,
        neo4j_password=settings.NEO4J_PASSWORD,
    )
    await graphiti.initialize()

    print("Seeding Ori knowledge base...")
    for item in SAMPLE_KNOWLEDGE:
        episode_id = await graphiti.add_episode(
            content=item["content"],
            source_name=item["source"],
            tenant_id="pilot_001",
        )
        print(f"  ✓ {item['source']} → {episode_id[:8]}...")

    print(f"\nDone. {len(SAMPLE_KNOWLEDGE)} items ingested.")
    print("\nTest queries:")
    print("  /query What are our payment terms?")
    print("  /query How do we handle client onboarding?")
    print("  /query What is our force majeure clause?")


if __name__ == "__main__":
    asyncio.run(seed())
