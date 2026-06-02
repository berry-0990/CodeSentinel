from fastapi import APIRouter, Depends, Query

from app.api.deps import get_current_user
from app.models.schemas import CVEDashboardResponse, UserPublic
from app.services.cve_service import cve_service

router = APIRouter(prefix="/cves", tags=["cves"])


@router.get("/dashboard", response_model=CVEDashboardResponse)
async def get_cve_dashboard(
    keyword: str = Query(default="github", min_length=2, max_length=64),
    days: int = Query(default=30, ge=1, le=120),
    _: UserPublic = Depends(get_current_user),
) -> CVEDashboardResponse:
    return await cve_service.fetch_dashboard(keyword=keyword, days=days)
