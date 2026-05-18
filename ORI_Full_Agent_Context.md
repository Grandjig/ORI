ORI_Full_Agent_Context.md# ORI — Full Agent Context
## Paste this entire document to your coding agent, top to bottom.

---

## BLOCK 1: WHAT ORI IS AND WHY IT EXISTS

Ori is one of two products inside a larger system called **Emi OS** — an AI operating system for human and organizational intelligence, built specifically for African professionals and businesses, starting in Lagos, Nigeria.

**The two products:**

**Emi** is the personal layer — a persistent AI chief of staff for an individual. It has a Soul (identity, values, goals), a Brain (personal knowledge graph), and an Agent Swarm that executes tasks on the person's behalf. It knows who you are, how you think, and gets smarter about you over time across every conversation. Think of it as a portable AI self — your second brain and executive layer in one. This is Phase 2.

**Ori** is the organizational layer — the Company Brain. It ingests everything a business knows (documents, emails, SOPs, client history, institutional know-how trapped in people's heads) and turns it into a living, queryable knowledge graph that AI agents can act on. It makes an entire company's intelligence accessible and executable. This is what you are building now — the MVP.

**Why Ori first:**

Y Combinator's Summer 2026 Request for Startups includes three categories that are literally describing Ori: "Company Brain" (a system that pulls knowledge out of fragmented business sources and turns it into an executable skills file for AI), "AI Operating System for Companies" (making your entire company queryable — every meeting, ticket, client interaction, all legible to an intelligence layer), and "AI-Native Service Companies" (don't sell software, sell the service). This is the exact product. YC wrote a request for it. Nobody has built it for Africa.

**What Ori is NOT:**

Ori is not a chatbot. It is not a SaaS tool with AI features bolted on. It is not a document search engine. It is infrastructure — the intelligence layer that runs underneath an entire company's operations, the way a database runs underneath an application. The goal is not to answer questions. The goal is to make entire departments executable by AI.

**The beachhead — why law firms first:**

Ori works for any company. The first customers are Lagos law firms because: their knowledge problem is the most acute (10 years of precedents, SOPs, and client history trapped in partners' heads and WhatsApp threads), they pay well (₦500k–₦3M/month contracts are normal for services they consider essential), and when a partner leaves they lose institutional memory worth millions. The product is identical for a consulting firm, a fintech, a real estate developer, or a hospital group. Law firms are the entry point, not the destination.

**The moat — the 20% nothing in open source has:**

~80% of the technical stack exists in MIT-licensed open source. The moat is: (1) African professional context — Nigerian pricing norms, regulatory environment, how Lagos businesses actually operate, Naira-denominated knowledge — baked in by deployment, not by design; (2) WhatsApp-first interface — Nigerian professionals live in WhatsApp, global Company Brain tools assume Slack; (3) collective intelligence — when 50 Nigerian firms are on Ori, anonymised cross-firm signals become a proprietary dataset no competitor can replicate from outside; (4) first mover — no one is building this for Nigeria.

**How Emi and Ori connect:**

The CEOs and founders who buy Ori for their companies are the first Emi customers. They trust the system already. You sell them their personal AI chief of staff after proving yourself at the organizational level. Ori builds the business. Emi is the personal layer that follows.

**The single sentence:**

Ori is the AI operating system for Nigerian businesses — the infrastructure that makes an entire company's knowledge queryable and executable, starting with professional services firms in Lagos.

---

## BLOCK 2: INSTRUCTIONAL PROMPT FOR THE CODING AGENT

```
You are a senior principal engineer implementing a system called Ori.
The full technical specification follows this prompt. It is your single source of truth.

CRITICAL RULES — read before touching any code:

1. The specification overrides your training data on ALL library choices,
   versions, APIs, and architecture decisions. Where your knowledge conflicts
   with the spec, the spec wins. No exceptions.

2. Do NOT substitute libraries you know for ones in the spec. If the spec says
   graphiti-core, you use graphiti-core. If it says mem0ai, you use mem0ai.
   If it says arq, you use arq. Do not replace with celery, langchain memory,
   MemGPT, or anything else you're more familiar with.

3. Do NOT add Cognee, Letta, unstructured[all-docs], or a LangGraph stub
   to Phase 1. These are explicitly excluded in the spec for stated reasons.

4. Import paths are exact. Use `from graphiti_core import Graphiti` exactly
   as written. Do not guess or infer alternative import paths.

5. All LLM calls go through litellm_client.py. Never call anthropic or openai
   SDKs directly anywhere in the codebase.

6. If you are unsure about a library's API that is in the spec, write the code
   exactly as shown in the spec and add a comment:
   `# verify API against installed version`. Do not invent method signatures.

7. Build in the order given in Part I (Week 1-2 first). Do not skip ahead.

8. When the spec is silent on an implementation detail, use the simplest
   possible approach. Do not add complexity the spec doesn't ask for.

The specification follows now. Read it entirely before writing a single line of code.
```

---

## BLOCK 3: FULL TECHNICAL SPECIFICATION

# ORI — Company Brain for Nigerian Professional Services
## Complete Build Instructions · SOTA 2026 Stack · CTO Prompt
**Version:** 2.0 · **Date:** May 2026 · **Interface:** Telegram MVP → WhatsApp Phase 3

---

## PART 1: TECH STACK (DEFINITIVE)

| Layer | Tool | Version | License | Why |
|-------|------|---------|---------|-----|
| **LLM Gateway** | LiteLLM | >=1.40.0 | MIT | Single interface for all providers, automatic failover, cost tracking |
| **Primary LLM** | DeepSeek V4 (API) | latest | MIT weights | Best cost/quality ratio |
| **Smart LLM** | Claude Sonnet 4.6 | claude-sonnet-4-20250514 | Commercial | Complex reasoning, synthesis tasks |
| **Fast LLM** | Gemini 2.0 Flash | gemini/gemini-2.0-flash | Commercial | High-volume, cheap classification |
| **Local fallback** | Qwen2.5:32b via Ollama | latest | Apache 2.0 | Dev without API costs |
| **Temporal KG** | Graphiti-core | >=0.3.0 | Apache 2.0 | Primary brain — temporal facts, entity resolution, hybrid search |
| **Graph DB** | Neo4j Community | 5.23 | GPL3 free | Graphiti backend |
| **Vector DB** | Qdrant | >=1.12.0 | Apache 2.0 | Semantic search layer |
| **App DB** | PostgreSQL | 16 | PostgreSQL | Tenants, documents, sessions |
| **Job Queue** | ARQ (async Redis Queue) | >=0.25.0 | MIT | Background ingestion jobs |
| **Cache/Queue** | Redis | 7.2 | BSD | ARQ backend |
| **Document Parser** | Docling | >=2.5.0 | MIT | PDF/DOCX/PPTX/XLSX → structured markdown |
| **ETL Workflows** | n8n | 1.74.0 | Fair Code | Gmail, Google Drive, Notion connectors |
| **Memory** | Mem0 | >=0.1.0 | Apache 2.0 | Per-user stateful memory, no separate server |
| **Backend** | FastAPI | >=0.115.0 | MIT | Async Python API |
| **Package mgr** | uv | latest | MIT | Fast Python deps |
| **Bot Interface** | python-telegram-bot | >=21.5 | LGPL | Telegram MVP |
| **Frontend** | Next.js 15 App Router | 15.x | MIT | Dashboard |
| **Graph viz** | Sigma.js + Graphology | latest | MIT | Knowledge graph viewer |
| **Auth** | API key per tenant | — | — | Phase 1 only. Clerk added Phase 3. |
| **Observability** | Langfuse | >=2.54.0 | MIT | LLM tracing + evals |
| **Deployment (dev)** | Docker Compose | v2.24+ | Apache 2.0 | Full local stack |
| **Deployment (prod)** | Hetzner VPS CX31 | — | — | €12/month, 8GB RAM, self-hosted |
| **Neo4j (prod)** | Neo4j AuraDB Free | — | — | Managed, free tier up to 200k nodes |
| **Qdrant (prod)** | Qdrant Cloud Free | — | — | Managed, 1GB free |

**Explicitly excluded and why:**
- **Cognee** → replaced by Graphiti directly. Cognee wraps Graphiti, has API instability, adds indirection.
- **Letta** → Phase 2+. Requires separate server. Mem0 handles Phase 1 memory with zero extra infrastructure.
- **LangGraph orchestrator stub** → Phase 2+. A stub routing to END adds complexity for zero value.
- **unstructured[all-docs]** → ~200MB redundant when Docling covers all needed formats.
- **Clerk** → Phase 3. Single API key per tenant for pilots.

---

## PART 2: ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────┐
│                         TELEGRAM INTERFACE                       │
│         /start  /query <q>  /ingest  /status  file upload        │
└─────────────────────────┬───────────────────────────────────────┘
                           │ webhook / polling
┌─────────────────────────▼───────────────────────────────────────┐
│                     FASTAPI BACKEND (:8000)                      │
│  POST /webhook/telegram  GET /api/v1/query  POST /api/v1/ingest  │
│  ARQ background worker (document ingestion jobs)                 │
└──────┬──────────────────┬──────────────────────────┬────────────┘
       │                  │                          │
┌──────▼──────┐  ┌────────▼─────────┐     ┌────────▼───────────┐
│   LiteLLM   │  │ GRAPHITI ENGINE  │     │   ARQ WORKER       │
│   Router    │  │ (temporal KG)    │     │   (async jobs)     │
│  DeepSeek   │  │  Neo4j backend   │     │                    │
│  Claude     │  │  Qdrant vectors  │     │  Docling parser    │
│  Gemini     │  │  Entity extract  │     │  → markdown        │
│  Qwen local │  │  Temporal facts  │     │  → graphiti.add_   │
└──────┬──────┘  └────────┬─────────┘     │    episode()       │
       │                  │               └────────────────────┘
       └──────────────────┘
              │
       ┌──────▼──────────────────────────────────────┐
       │           MEM0 MEMORY LAYER                  │
       │  Per-user session memory (cross-conversation)│
       └─────────────────────────────────────────────┘

INGESTION SOURCES:
  Telegram file upload → ARQ job → Docling → Graphiti
  n8n Gmail workflow  → POST /api/v1/ingest → ARQ job (Pub/Sub webhooks, instant)
  n8n Drive workflow  → POST /api/v1/ingest → ARQ job (file change notifications)
  n8n Notion workflow → POST /api/v1/ingest → ARQ job (polling every 5 min)
  n8n Slack workflow  → Slack Events API → POST /api/v1/ingest → ARQ job
  n8n Jira/Linear/Asana → webhooks → POST /api/v1/ingest → ARQ job
  n8n Google Calendar → webhook → POST /api/v1/ingest → ARQ job
  n8n Outlook/Teams   → Microsoft Graph webhooks → POST /api/v1/ingest → ARQ job
  Dashboard upload    → POST /api/v1/ingest → ARQ job

AMBIENT INGESTION (continuous, no manual upload needed):
  WhatsApp Business API → Meta webhook → WhatsApp connector → ARQ job:
    ├─ Text messages → Graphiti.add_episode() directly
    ├─ Voice notes → Whisper transcription → Graphiti.add_episode()
    └─ Documents/images → Docling parsing → Graphiti.add_episode()
  
  WhatsApp Chat Export (.txt) → Docling parser → bulk Graphiti ingestion (pilot stopgap)
  
  Recall.ai (meeting bot) → webhook → Meetings connector → Graphiti.add_episode()
    ├─ Full transcript with speaker labels
    ├─ Participant metadata
    └─ Platform detection (Zoom/Google Meet/Teams/Webex)
  
  Audio uploads (any) → Whisper transcription → Graphiti.add_episode()
    ├─ Recorded phone calls
    ├─ Uploaded audio files
    └─ Voice notes from any channel

WHAT HAPPENS WHEN A MESSAGE ARRIVES (ambient flow):
```
WhatsApp message received
        ↓
Meta webhook → FastAPI → ARQ queues job (milliseconds)
        ↓
Graphiti.add_episode(content, valid_at=message_timestamp)
        ↓
Graphiti LLM (DeepSeek V4) runs internally:
  — Extracts entities: Person, Company, Topic, Amount, Date, Decision
  — Resolves entities: is "Tunde" = "T. Balogun" from the March email? YES → same node
  — Creates temporal fact: valid_at=now, invalid_at=null (still true)
  — Detects contradictions: "payment term is 30 days" conflicts with old fact
    → old fact gets invalid_at=now, new fact takes over
  — Maps relationships: this message → Zenith Bank deal → connects to January email chain
        ↓
Neo4j graph updated. Knowledge is live.
```

MEETING INGESTION FLOW:
```
Recall.ai bot joins meeting → meeting ends → webhook fires with:
- Full transcript with speaker labels and timestamps
- "Tunde said at 14:32: we're extending the deadline to June 30"

Your backend receives it → Graphiti ingests it:
- Extracts decision "deadline extended to June 30" as a temporal fact
- Links to existing "Zenith Bank deal" entity
- Invalidates old "deadline April 15" fact
- Connects to Tunde Balogun's entity node

Three months later: /query What was decided about the Zenith Bank deadline?
→ Graphiti traverses the graph → finds full timeline
→ LLM synthesises: "Originally April 15. Extended to June 30 in meeting on [date]. Tunde confirmed."
```

THE CORE INSIGHT:
You're not "training" a model. Graphiti builds a living knowledge graph —
every fact has a timestamp, every entity gets resolved, every relationship gets mapped.
When a WhatsApp message arrives mentioning "the Zenith Bank deal," Graphiti knows
that's the same deal referenced in an email three months ago, a meeting transcript
two weeks ago, and a contract uploaded last year. It connects them automatically.

PHASE 2 ADDITION (week 7+):
  LangGraph Supervisor
    ├→ Research Agent (Graphiti search + LLM synthesis)
    ├→ Comms Agent (draft comms from firm knowledge)
    └→ Billing Agent (time/fee tracking)
```

---

## PART 3: COMPLETE BUILD SPECIFICATION

### PART A: TECHNOLOGY STACK

Backend: Python 3.12, FastAPI >=0.115.0, uv package manager
LLM Gateway: LiteLLM >=1.40.0 (routes to DeepSeek/Claude/Gemini/Ollama)
Primary model: deepseek/deepseek-chat (DeepSeek V4 API)
Reasoning model: claude-sonnet-4-20250514 (complex synthesis)
Fast model: gemini/gemini-2.0-flash (classification, high-volume)
Local dev: qwen2.5:32b via Ollama
Knowledge Graph: graphiti-core >=0.3.0 with Neo4j 5.23 backend + Qdrant 1.12
Document parsing: Docling >=2.5.0
Memory layer: Mem0 >=0.1.0 (per-user stateful memory)
Job queue: ARQ >=0.25.0 (async Redis queue for background ingestion)
App database: PostgreSQL 16 (SQLModel ORM)
Telegram: python-telegram-bot >=21.5
ETL: n8n 1.74.0 (self-hosted, Gmail/Drive connectors)
Observability: Langfuse >=2.54.0 (self-hosted, separate postgres DB)
Frontend: Next.js 15 App Router, TypeScript, Tailwind CSS
Graph viz: Sigma.js + Graphology + @react-sigma/core
Infrastructure: Docker Compose (dev), Hetzner VPS (prod)

Python version: 3.12 (NOT 3.11)
Package manager: uv (NOT pip, NOT poetry)
Async: ALL IO-bound code must be async/await with asyncio
Logging: structlog throughout
Config: pydantic-settings v2 from .env
Error handling: tenacity for retries on LLM and graph calls

### PART B: FOLDER STRUCTURE

Create this exact structure:

```
ori-mvp/
├── docker-compose.yml
├── .env.example
├── .env                          # gitignored
├── Makefile                      # dev shortcuts
│
├── backend/
│   ├── pyproject.toml
│   ├── .python-version           # 3.12
│   └── src/
│       ├── __init__.py
│       ├── main.py               # FastAPI app + lifespan
│       ├── config.py             # Settings from .env
│       ├── worker.py             # ARQ worker entrypoint
│       ├── api/
│       │   ├── health.py
│       │   ├── ingest.py         # POST /api/v1/ingest
│       │   ├── query.py          # POST /api/v1/query
│       │   └── tenants.py        # Tenant CRUD
│       ├── core/
│       │   ├── graphiti_client.py
│       │   ├── litellm_client.py
│       │   ├── mem0_client.py
│       │   └── search.py
│       ├── ingest/
│       │   ├── docling_parser.py
│       │   ├── jobs.py
│       │   └── connectors/
│       │       ├── gmail.py
│       │       └── drive.py
│       ├── agents/               # Phase 2 stubs only
│       │   ├── research.py
│       │   └── comms.py
│       ├── telegram/
│       │   ├── bot.py
│       │   ├── webhook.py
│       │   └── formatters.py
│       └── models/
│           ├── tenant.py
│           ├── document.py
│           └── session.py
│
├── frontend/
│   ├── package.json
│   └── src/
│       └── app/
│           ├── layout.tsx
│           ├── page.tsx
│           ├── (dashboard)/
│           │   ├── knowledge/page.tsx
│           │   ├── documents/page.tsx
│           │   └── query/page.tsx
│           └── api/
│               └── query/route.ts
│
├── n8n/
│   └── workflows/
│       ├── gmail_sync.json
│       └── drive_sync.json
│
├── infra/
│   ├── neo4j/init.cypher
│   ├── postgres/init.sql
│   └── nginx/nginx.conf
│
└── demo/
    ├── seed.py
    └── sample_docs/
```

### PART C: DOCKER COMPOSE

```yaml
version: "3.9"

services:
  neo4j:
    image: neo4j:5.23-community
    container_name: ori_neo4j
    ports:
      - "7474:7474"
      - "7687:7687"
    environment:
      - NEO4J_AUTH=neo4j/ori_neo4j_password
      - NEO4J_PLUGINS=["apoc"]
      - NEO4J_dbms_security_procedures_unrestricted=apoc.*
      - NEO4J_server_memory_heap_initial__size=512m
      - NEO4J_server_memory_heap_max__size=1G
    volumes:
      - neo4j_data:/data
      - neo4j_logs:/logs
      - ./infra/neo4j/init.cypher:/docker-entrypoint-initdb.d/init.cypher:ro
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "neo4j", "status"]
      interval: 15s
      timeout: 10s
      retries: 5

  qdrant:
    image: qdrant/qdrant:v1.12.0
    container_name: ori_qdrant
    ports:
      - "6333:6333"
      - "6334:6334"
    volumes:
      - qdrant_data:/qdrant/storage
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:6333/healthz"]
      interval: 10s
      retries: 5

  postgres:
    image: postgres:16-alpine
    container_name: ori_postgres
    ports:
      - "5432:5432"
    environment:
      - POSTGRES_USER=ori
      - POSTGRES_PASSWORD=ori_pg_password
      - POSTGRES_DB=ori_main
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./infra/postgres/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ori"]
      interval: 5s
      retries: 10

  redis:
    image: redis:7.2-alpine
    container_name: ori_redis
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      retries: 5

  n8n:
    image: docker.n8n.io/n8nio/n8n:1.74.0
    container_name: ori_n8n
    ports:
      - "5678:5678"
    environment:
      - N8N_HOST=localhost
      - N8N_PORT=5678
      - N8N_PROTOCOL=http
      - GENERIC_TIMEZONE=Africa/Lagos
      - TZ=Africa/Lagos
      - DB_TYPE=postgresdb
      - DB_POSTGRESDB_HOST=postgres
      - DB_POSTGRESDB_PORT=5432
      - DB_POSTGRESDB_DATABASE=ori_main
      - DB_POSTGRESDB_USER=ori
      - DB_POSTGRESDB_PASSWORD=ori_pg_password
      - N8N_BASIC_AUTH_ACTIVE=true
      - N8N_BASIC_AUTH_USER=admin
      - N8N_BASIC_AUTH_PASSWORD=n8n_admin_password
    volumes:
      - n8n_data:/home/node/.n8n
    depends_on:
      postgres:
        condition: service_healthy
    restart: unless-stopped

  langfuse:
    image: langfuse/langfuse:2
    container_name: ori_langfuse
    ports:
      - "3001:3000"
    environment:
      - DATABASE_URL=postgresql://ori:ori_pg_password@postgres:5432/ori_langfuse
      - NEXTAUTH_SECRET=CHANGE_ME_32_CHARS_RANDOM
      - SALT=CHANGE_ME_32_CHARS_RANDOM
      - ENCRYPTION_KEY=CHANGE_ME_64_HEX_CHARS
      - TELEMETRY_ENABLED=false
      - NEXTAUTH_URL=http://localhost:3001
    depends_on:
      postgres:
        condition: service_healthy
    restart: unless-stopped

  ollama:
    image: ollama/ollama:latest
    container_name: ori_ollama
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama
    restart: unless-stopped
    profiles: ["local-llm"]

volumes:
  neo4j_data:
  neo4j_logs:
  qdrant_data:
  postgres_data:
  redis_data:
  n8n_data:
  ollama_data:
```

### PART D: ENVIRONMENT VARIABLES

```bash
# App
APP_ENV=development
DEBUG=true
API_SECRET_KEY=generate_32_char_random_string

# LLM
DEEPSEEK_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GEMINI_API_KEY=AIza...
OLLAMA_BASE_URL=http://localhost:11434

# Model routing
PRIMARY_MODEL=deepseek/deepseek-chat
REASONING_MODEL=claude-sonnet-4-20250514
FAST_MODEL=gemini/gemini-2.0-flash
LOCAL_MODEL=ollama/qwen2.5:32b

# Telegram
TELEGRAM_BOT_TOKEN=123456789:ABCdef...
TELEGRAM_WEBHOOK_URL=

# Databases
DATABASE_URL=postgresql://ori:ori_pg_password@localhost:5432/ori_main
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=ori_neo4j_password
QDRANT_URL=http://localhost:6333
REDIS_URL=redis://localhost:6379

# Mem0
MEM0_API_KEY=

# Langfuse
LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_SECRET_KEY=sk-lf-...
LANGFUSE_HOST=http://localhost:3001

# n8n
N8N_WEBHOOK_SECRET=generate_32_char_random
```

### PART E: BACKEND pyproject.toml

```toml
[project]
name = "ori-backend"
version = "0.2.0"
description = "Ori Company Brain"
requires-python = ">=3.12,<3.13"
dependencies = [
    "fastapi[standard]>=0.115.0",
    "uvicorn[standard]>=0.32.0",
    "python-multipart>=0.0.12",
    "litellm>=1.40.0",
    "graphiti-core>=0.3.0",
    "mem0ai>=0.1.0",
    "docling>=2.5.0",
    "langgraph>=0.2.0",
    "langchain-core>=0.3.0",
    "sqlmodel>=0.0.22",
    "psycopg2-binary>=2.9.10",
    "neo4j>=5.26.0",
    "qdrant-client>=1.12.0",
    "arq>=0.25.0",
    "redis>=5.2.0",
    "python-telegram-bot[job-queue]>=21.5",
    "langfuse>=2.54.0",
    "pydantic>=2.9.0",
    "pydantic-settings>=2.6.0",
    "python-dotenv>=1.0.0",
    "httpx>=0.27.0",
    "tenacity>=9.0.0",
    "structlog>=24.4.0",
    "aiofiles>=24.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.3.0",
    "pytest-asyncio>=0.24.0",
    "ruff>=0.7.0",
]

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.pytest.ini_options]
asyncio_mode = "auto"
```

### PART F: ALL CORE SOURCE FILES

---

**FILE: backend/src/config.py**

```python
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

    TELEGRAM_BOT_TOKEN: str
    TELEGRAM_WEBHOOK_URL: str | None = None

    DATABASE_URL: str
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str
    QDRANT_URL: str = "http://localhost:6333"
    REDIS_URL: str = "redis://localhost:6379"

    MEM0_API_KEY: str | None = None

    LANGFUSE_PUBLIC_KEY: str | None = None
    LANGFUSE_SECRET_KEY: str | None = None
    LANGFUSE_HOST: str = "http://localhost:3001"

    N8N_WEBHOOK_SECRET: str = "change_me"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

@lru_cache
def get_settings() -> Settings:
    return Settings()
```

---

**FILE: backend/src/core/graphiti_client.py**

```python
"""
Graphiti temporal knowledge graph client.
PRIMARY BRAIN. All company knowledge lives here.
Temporal facts: every fact has valid_at/invalid_at — knowledge updates itself.
"""
from graphiti_core import Graphiti
from graphiti_core.nodes import EpisodeType
from datetime import datetime, timezone
from typing import Optional
import structlog

logger = structlog.get_logger()

class GraphitiClient:
    def __init__(self, neo4j_uri: str, neo4j_user: str, neo4j_password: str):
        self.graphiti = Graphiti(neo4j_uri, neo4j_user, neo4j_password)
        self._initialized = False

    async def initialize(self):
        """
        Call ONCE at application startup.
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
        )

        logger.info("graphiti.episode_added", tenant=tenant_id, source=source_name, chars=len(content))
        return str(episode.uuid)

    async def search(self, query: str, tenant_id: str, num_results: int = 10) -> list[dict]:
        """Hybrid search: semantic + graph traversal + temporal awareness."""
        results = await self.graphiti.search(query=query, num_results=num_results)

        tenant_results = [
            {
                "fact": r.fact,
                "score": r.score,
                "valid_at": str(r.valid_at) if hasattr(r, "valid_at") else None,
                "source": r.name if hasattr(r, "name") else source_name,
            }
            for r in results
            if tenant_id in (r.name or "")
        ]

        logger.info("graphiti.search", tenant=tenant_id, query=query[:100], results=len(tenant_results))
        return tenant_results

    async def reset_tenant(self, tenant_id: str):
        """
        Delete all episodes for a tenant.
        ONLY call from explicit admin action. NEVER at startup.
        """
        logger.warning("graphiti.reset_tenant", tenant=tenant_id)
        async with self.graphiti.driver.session() as session:
            await session.run(
                "MATCH (e:Episodic) WHERE e.name STARTS WITH $prefix DETACH DELETE e",
                prefix=f"{tenant_id}::",
            )
```

---

**FILE: backend/src/core/litellm_client.py**

```python
"""
LiteLLM wrapper. ALL LLM calls go through here.
Handles: retry, fallback, cost tracking, Langfuse tracing.
"""
import litellm
from litellm import acompletion
from config import get_settings
import structlog

logger = structlog.get_logger()
settings = get_settings()

litellm.success_callback = ["langfuse"]
litellm.failure_callback = ["langfuse"]

if settings.ANTHROPIC_API_KEY:
    litellm.anthropic_key = settings.ANTHROPIC_API_KEY
if settings.DEEPSEEK_API_KEY:
    import os
    os.environ["DEEPSEEK_API_KEY"] = settings.DEEPSEEK_API_KEY

async def complete(
    prompt: str,
    system: str | None = None,
    model: str | None = None,
    temperature: float = 0.1,
    max_tokens: int = 2048,
    tenant_id: str = "unknown",
) -> str:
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
            fallbacks=[settings.PRIMARY_MODEL, settings.REASONING_MODEL, settings.FAST_MODEL],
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
    if not context_facts:
        return "I don't have information about that yet. Upload relevant documents to teach me."

    facts_text = "\n".join([
        f"- {f['fact']}" + (f" (as of {f['valid_at']})" if f.get("valid_at") else "")
        for f in context_facts[:8]
    ])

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
```

---

**FILE: backend/src/core/mem0_client.py**

```python
"""
Mem0 memory layer. Per-user stateful memory across conversations.
Self-hosted on existing Qdrant — no extra server.
"""
from mem0 import Memory
from config import get_settings
import structlog

logger = structlog.get_logger()
settings = get_settings()

MEM0_CONFIG = {
    "vector_store": {
        "provider": "qdrant",
        "config": {"url": settings.QDRANT_URL, "collection_name": "ori_mem0"},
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

_mem0_instance: Memory | None = None

def get_mem0() -> Memory:
    global _mem0_instance
    if _mem0_instance is None:
        _mem0_instance = Memory.from_config(MEM0_CONFIG)  # verify API against installed version
        logger.info("mem0.initialized")
    return _mem0_instance

async def remember(user_id: str, content: str, tenant_id: str) -> None:
    mem0 = get_mem0()
    mem0.add(content, user_id=f"{tenant_id}::{user_id}")  # verify API against installed version

async def recall(user_id: str, query: str, tenant_id: str) -> str:
    mem0 = get_mem0()
    results = mem0.search(query, user_id=f"{tenant_id}::{user_id}")  # verify API against installed version
    if not results:
        return ""
    return "\n".join([r["memory"] for r in results[:3]])
```

---

**FILE: backend/src/core/search.py**

```python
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
    facts = await graphiti.search(question, tenant_id=tenant_id, num_results=num_results)
    user_memory = await recall(user_id=user_id, query=question, tenant_id=tenant_id)

    enriched_question = f"[User context: {user_memory}]\n\nQuestion: {question}" if user_memory else question

    return await synthesize_answer(
        question=enriched_question,
        context_facts=facts,
        tenant_id=tenant_id,
        firm_name=firm_name,
    )
```

---

**FILE: backend/src/ingest/docling_parser.py**

```python
"""
Docling document parser (IBM, MIT).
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
        raise ValueError(f"File too large: {size_mb:.1f}MB. Maximum: {MAX_FILE_SIZE_MB}MB.")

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

    logger.info("docling.parsed", file=file_path, chars=len(markdown), pages=page_count)
    return {
        "markdown": markdown,
        "metadata": {"title": title, "page_count": page_count, "char_count": len(markdown)},
    }
```

---

**FILE: backend/src/ingest/jobs.py**

```python
"""ARQ background jobs. All ingestion runs here."""
from ingest.docling_parser import parse_document
from core.graphiti_client import GraphitiClient
import structlog
import os

logger = structlog.get_logger()

async def ingest_document_job(
    ctx: dict,
    file_path: str,
    tenant_id: str,
    source_name: str,
    firm_name: str,
) -> dict:
    graphiti: GraphitiClient = ctx["graphiti"]

    try:
        parsed = await parse_document(file_path)
        markdown = parsed["markdown"]
        chunks = _chunk_text(markdown, chunk_size=4000, overlap=200)
        episode_ids = []

        for i, chunk in enumerate(chunks):
            episode_id = await graphiti.add_episode(
                content=chunk,
                source_name=f"{source_name}_chunk_{i}",
                tenant_id=tenant_id,
            )
            episode_ids.append(episode_id)

        if os.path.exists(file_path) and "/tmp/" in file_path:
            os.remove(file_path)

        logger.info("jobs.ingest_complete", tenant=tenant_id, source=source_name, chunks=len(chunks))
        return {"status": "success", "episode_ids": episode_ids, "chunks": len(chunks)}

    except Exception as e:
        logger.error("jobs.ingest_failed", tenant=tenant_id, error=str(e))
        raise

def _chunk_text(text: str, chunk_size: int = 4000, overlap: int = 200) -> list[str]:
    paragraphs = text.split("\n\n")
    chunks, current, current_len = [], [], 0

    for para in paragraphs:
        if current_len + len(para) > chunk_size and current:
            chunks.append("\n\n".join(current))
            current = [current[-1]] if overlap > 0 else []
            current_len = len(current[0]) if current else 0
        current.append(para)
        current_len += len(para)

    if current:
        chunks.append("\n\n".join(current))
    return chunks if chunks else [text]
```

---

**FILE: backend/src/worker.py**

```python
"""ARQ worker. Run: python -m arq src.worker.WorkerSettings"""
from arq.connections import RedisSettings
from core.graphiti_client import GraphitiClient
from ingest.jobs import ingest_document_job
from config import get_settings
import structlog

logger = structlog.get_logger()
settings = get_settings()

async def startup(ctx: dict):
    graphiti = GraphitiClient(
        neo4j_uri=settings.NEO4J_URI,
        neo4j_user=settings.NEO4J_USER,
        neo4j_password=settings.NEO4J_PASSWORD,
    )
    await graphiti.initialize()
    ctx["graphiti"] = graphiti
    logger.info("worker.startup_complete")

async def shutdown(ctx: dict):
    logger.info("worker.shutdown")

class WorkerSettings:
    functions = [ingest_document_job]
    on_startup = startup
    on_shutdown = shutdown
    redis_settings = RedisSettings.from_dsn(settings.REDIS_URL)
    max_jobs = 4
    job_timeout = 300
```

---

**FILE: backend/src/telegram/bot.py**

```python
"""
Telegram bot handlers.
/start — welcome
/query <question> — query the Company Brain
/status — system status
Plain text → treated as query
File upload → queued for ingestion
"""
from telegram import Update, Document
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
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
    return {"tenant_id": "pilot_001", "firm_name": "Your Company", "authorized": True}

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
        await update.message.reply_text("Usage: `/query What is our standard contract term?`", parse_mode=ParseMode.MARKDOWN)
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
            "File exceeds Telegram's 20MB limit. Please upload via the web dashboard instead."
        )
        return

    ALLOWED = {".pdf", ".docx", ".pptx", ".xlsx", ".txt"}
    ext = os.path.splitext(document.file_name)[1].lower()
    if ext not in ALLOWED:
        await update.message.reply_text(f"Unsupported type `{ext}`. Supported: {', '.join(ALLOWED)}", parse_mode=ParseMode.MARKDOWN)
        return

    msg = await update.message.reply_text(f"📄 *{document.file_name}* received. Queuing ingestion...", parse_mode=ParseMode.MARKDOWN)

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
            f"✅ *{document.file_name}* queued (job `{job.job_id[:8]}`).\nI'll learn from it shortly.",
            parse_mode=ParseMode.MARKDOWN,
        )
    except Exception as e:
        logger.error("telegram.document_failed", error=str(e))
        await msg.edit_text("Failed to queue document. Please try again.")

async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("*Ori Status:* Operational ✅\nUse `/query <question>` to search.", parse_mode=ParseMode.MARKDOWN)

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.error("telegram.error", error=str(context.error))

def build_application() -> Application:
    app = Application.builder().token(settings.TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("query", query_command))
    app.add_handler(CommandHandler("status", status_command))
    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_message))
    app.add_error_handler(error_handler)
    return app
```

---

**FILE: backend/src/main.py**

```python
"""FastAPI entrypoint. Manages lifecycle."""
from fastapi import FastAPI, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from telegram import Update
from telegram.ext import Application
from core.graphiti_client import GraphitiClient
from telegram.bot import build_application, set_graphiti
from api import health, ingest, query, tenants
from config import get_settings
import structlog

logger = structlog.get_logger()
settings = get_settings()

_telegram_app: Application | None = None
_graphiti: GraphitiClient | None = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global _telegram_app, _graphiti

    _graphiti = GraphitiClient(
        neo4j_uri=settings.NEO4J_URI,
        neo4j_user=settings.NEO4J_USER,
        neo4j_password=settings.NEO4J_PASSWORD,
    )
    await _graphiti.initialize()
    set_graphiti(_graphiti)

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

    logger.info("ori.startup_complete")
    yield

    if _telegram_app:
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

@app.post("/webhook/telegram")
async def telegram_webhook(request: Request):
    data = await request.json()
    update = Update.de_json(data, _telegram_app.bot)
    await _telegram_app.process_update(update)
    return Response(status_code=status.HTTP_200_OK)

@app.get("/")
async def root():
    return {"app": "Ori", "version": "0.2.0", "status": "operational"}
```

---

**FILE: backend/src/api/query.py**

```python
from fastapi import APIRouter, HTTPException, Header
from pydantic import BaseModel
from core.search import query_brain
from config import get_settings
import structlog

router = APIRouter(tags=["query"])
logger = structlog.get_logger()
settings = get_settings()

class QueryRequest(BaseModel):
    question: str
    tenant_id: str
    user_id: str = "dashboard_user"

class QueryResponse(BaseModel):
    answer: str
    tenant_id: str

@router.post("/", response_model=QueryResponse)
async def query_knowledge(req: QueryRequest, x_api_key: str = Header(...)):
    if x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
    from main import _graphiti
    if not _graphiti:
        raise HTTPException(status_code=503, detail="Knowledge graph not ready")
    answer = await query_brain(
        question=req.question,
        tenant_id=req.tenant_id,
        user_id=req.user_id,
        firm_name="Your Company",
        graphiti=_graphiti,
    )
    return QueryResponse(answer=answer, tenant_id=req.tenant_id)
```

---

**FILE: backend/src/api/ingest.py**

```python
from fastapi import APIRouter, HTTPException, Header, UploadFile, File, Form
from pydantic import BaseModel
from config import get_settings
from arq import create_pool
from arq.connections import RedisSettings
import structlog
import os

router = APIRouter(tags=["ingest"])
logger = structlog.get_logger()
settings = get_settings()

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    tenant_id: str = Form(...),
    x_api_key: str = Header(...),
):
    if x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    content = await file.read()
    if len(content) > 50 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="File too large. Max 50MB.")

    os.makedirs("/tmp/ori_uploads", exist_ok=True)
    ext = os.path.splitext(file.filename)[1].lower()
    file_path = f"/tmp/ori_uploads/{tenant_id}_{file.filename}"

    with open(file_path, "wb") as f:
        f.write(content)

    pool = await create_pool(RedisSettings.from_dsn(settings.REDIS_URL))
    job = await pool.enqueue_job(
        "ingest_document_job",
        file_path=file_path,
        tenant_id=tenant_id,
        source_name=file.filename,
        firm_name="Your Company",
    )
    return {"job_id": job.job_id, "filename": file.filename, "status": "queued"}

class N8NIngestPayload(BaseModel):
    tenant_id: str
    source: str
    content: str
    source_name: str
    webhook_secret: str

@router.post("/n8n")
async def ingest_from_n8n(payload: N8NIngestPayload):
    if payload.webhook_secret != settings.N8N_WEBHOOK_SECRET:
        raise HTTPException(status_code=401, detail="Invalid webhook secret")
    from main import _graphiti
    if not _graphiti:
        raise HTTPException(status_code=503, detail="Knowledge graph not ready")
    episode_id = await _graphiti.add_episode(
        content=payload.content,
        source_name=f"{payload.source}::{payload.source_name}",
        tenant_id=payload.tenant_id,
    )
    return {"episode_id": episode_id, "status": "ingested"}
```

---

**FILE: backend/src/api/health.py**

```python
from fastapi import APIRouter
from datetime import datetime

router = APIRouter(tags=["health"])

@router.get("/")
async def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}

@router.get("/ready")
async def readiness():
    return {"ready": True}
```

---

**FILE: backend/src/api/tenants.py**

```python
"""Tenant management. Phase 1: stub. Phase 3: full CRUD."""
from fastapi import APIRouter
router = APIRouter(tags=["tenants"])

@router.get("/")
async def list_tenants():
    # TODO Phase 3: return from PostgreSQL
    return [{"tenant_id": "pilot_001", "name": "Pilot Client"}]
```

---

**FILE: infra/neo4j/init.cypher**

```cypher
CREATE CONSTRAINT episodic_uuid IF NOT EXISTS
FOR (e:Episodic) REQUIRE e.uuid IS UNIQUE;

CREATE CONSTRAINT entity_uuid IF NOT EXISTS
FOR (e:Entity) REQUIRE e.uuid IS UNIQUE;

CREATE INDEX episodic_name IF NOT EXISTS
FOR (e:Episodic) ON (e.name);

CREATE INDEX entity_name IF NOT EXISTS
FOR (e:Entity) ON (e.name);
```

---

**FILE: infra/postgres/init.sql**

```sql
CREATE DATABASE ori_langfuse;

\c ori_main;

CREATE SCHEMA IF NOT EXISTS ori;

CREATE TABLE IF NOT EXISTS ori.tenants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    api_key VARCHAR(255) UNIQUE NOT NULL DEFAULT encode(gen_random_bytes(32), 'hex'),
    telegram_chat_ids BIGINT[] DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS ori.documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID REFERENCES ori.tenants(id) ON DELETE CASCADE,
    filename VARCHAR(500) NOT NULL,
    source VARCHAR(50) NOT NULL,
    file_size_bytes BIGINT,
    status VARCHAR(20) DEFAULT 'queued',
    episode_ids TEXT[] DEFAULT '{}',
    error_message TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    completed_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS ori.telegram_sessions (
    chat_id BIGINT PRIMARY KEY,
    tenant_id UUID REFERENCES ori.tenants(id) ON DELETE CASCADE,
    username VARCHAR(255),
    last_active TIMESTAMPTZ DEFAULT NOW(),
    session_data JSONB DEFAULT '{}'
);

INSERT INTO ori.tenants (name, slug) VALUES ('Pilot Client', 'pilot_001')
ON CONFLICT (slug) DO NOTHING;
```

---

**FILE: demo/seed.py**

```python
"""
Load sample knowledge before first demo.
Run: cd backend && uv run python ../demo/seed.py
Test: /query What is our standard contract payment terms?
"""
import asyncio
import sys
sys.path.insert(0, "backend/src")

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
```

---

**FILE: Makefile**

```makefile
.PHONY: up down backend worker frontend seed logs install setup

up:
	docker compose up -d
	@sleep 5
	@docker compose ps

down:
	docker compose down

backend:
	cd backend && uv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

worker:
	cd backend && uv run python -m arq src.worker.WorkerSettings

frontend:
	cd frontend && npm run dev

seed:
	cd backend && uv run python ../demo/seed.py

logs:
	docker compose logs -f neo4j qdrant postgres redis

install:
	cd backend && uv sync
	cd frontend && npm install

setup: up install seed
	@echo ""
	@echo "Ori is ready."
	@echo "Run 'make backend' in one terminal."
	@echo "Run 'make worker' in another terminal."
	@echo "Then test: /query What are our payment terms?"
```

### PART G: BUILD SEQUENCE

```
WEEK 1-2: Foundation + working query
[ ] Folder structure created exactly as per Part B
[ ] docker-compose.yml created, docker compose up, all services healthy
[ ] pyproject.toml created, uv sync completes
[ ] .python-version file contains: 3.12
[ ] config.py reads .env correctly
[ ] graphiti_client.py — initialize() runs without error
[ ] Neo4j browser at localhost:7474 shows running instance
[ ] litellm_client.py — complete() returns text
[ ] demo/seed.py runs, 4 items ingested
[ ] Telegram /start responds
[ ] Telegram /query What are our payment terms? returns correct answer
MILESTONE: Working query from Telegram over seeded knowledge.

WEEK 3-4: Full ingestion pipeline
[ ] docling_parser.py — parse_document() returns markdown from a real PDF
[ ] worker.py — ARQ worker starts, accepts jobs
[ ] jobs.py — ingest_document_job executes end to end
[ ] Telegram document upload → queued → ingested → queryable
[ ] mem0_client.py — remember() and recall() working
[ ] api/ingest.py — /api/v1/ingest/upload works from curl
[ ] api/query.py — /api/v1/query works from curl
MILESTONE: Upload real document via Telegram, query its contents.

WEEK 5-6: Dashboard + connectors
[ ] Next.js 15 frontend scaffolded with Tailwind
[ ] Document upload page
[ ] Query page with text input and answer display
[ ] Sigma.js knowledge graph viewer (basic)
[ ] n8n Gmail/Drive workflows hitting /api/v1/ingest/n8n
[ ] Langfuse showing all LLM traces at localhost:3001
MILESTONE: First pilot client live and paying.

WEEK 7-10: Phase 2 agents
[ ] LangGraph supervisor pattern
[ ] Research agent
[ ] Comms agent
[ ] resolve_tenant() reading from PostgreSQL (multi-tenant)
MILESTONE: 3 paying clients.
```

### PART H: CRITICAL RULES SUMMARY

1. `from graphiti_core import Graphiti` — exact import, no variation
2. NEVER call prune/reset at startup — only in reset_tenant() on explicit admin action
3. ALL Docling calls run in ARQ background jobs or asyncio thread pool — never block FastAPI
4. ALL LLM calls go through litellm_client.py — never call anthropic/openai SDKs directly
5. Every episode name prefixed with `{tenant_id}::` — tenant data never mixes
6. Telegram file limit is 20MB — check file_size before downloading, redirect large files to dashboard
7. Python 3.12, uv only, structlog only, pydantic-settings v2
8. agents/ directory = Phase 2 stubs with TODO comments only — not wired in Phase 1
9. Langfuse uses ori_langfuse database, not ori_main
10. When unsure of a library API: write as shown and add `# verify API against installed version`

### PART I: START HERE

1. Read this entire document
2. Create folder structure from Part B
3. Create docker-compose.yml from Part C
4. Create .env from Part D template
5. Write pyproject.toml from Part E
6. Write all source files from Part F
7. Run: `docker compose up -d`
8. Run: `cd backend && uv sync`
9. Run: `cd backend && uv run python ../demo/seed.py`
10. Run backend (terminal 1): `make backend`
11. Run worker (terminal 2): `make worker`
12. Send to Telegram bot: `/query What are our payment terms?`
13. Verify correct answer returned. If yes: system is operational.
```

---

*End of ORI Full Agent Context — May 2026*
