from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.models.schemas import RepoScanResponse, ScanRequest, UserPublic
from app.services.github_service import github_service
from app.services.scanner_service import scanner_service

router = APIRouter(prefix="/scan", tags=["scan"])


@router.get("/repositories")
def list_sample_repositories(_: UserPublic = Depends(get_current_user)) -> list[dict]:
    return github_service.list_sample_repositories()


@router.get("/sample")
def get_sample_scan(_: UserPublic = Depends(get_current_user)) -> dict:
    return scanner_service.get_dummy_scan_payload()


@router.post("/repository", response_model=RepoScanResponse)
def scan_repository(
    payload: ScanRequest,
    _: UserPublic = Depends(get_current_user),
) -> RepoScanResponse:
    return scanner_service.scan_repository(payload)
