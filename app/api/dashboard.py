from fastapi import APIRouter, Depends
from app.services.record_service import RecordService
from app.core.auth import require_analyst
from app.core.dependencies import get_record_service

router = APIRouter()

@router.get("/dashboard/summary")
async def get_summary(
    current_user: dict = Depends(require_analyst),
    service: RecordService = Depends(get_record_service)
):
    return await service.get_summary()