"""Tenant management. Phase 1: stub. Phase 3: full CRUD."""
from fastapi import APIRouter

router = APIRouter(tags=["tenants"])


@router.get("/")
async def list_tenants():
    # TODO Phase 3: return from PostgreSQL
    return [{"tenant_id": "pilot_001", "name": "Pilot Client"}]
