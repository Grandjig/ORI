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
