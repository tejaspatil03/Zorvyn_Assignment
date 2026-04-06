from fastapi import APIRouter, Depends, HTTPException, Query
from app.services.record_service import RecordService
from app.core.auth import require_admin, require_viewer
from app.core.dependencies import get_record_service
from app.models.financial_record import FinancialRecord
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter()

class RecordCreate(BaseModel):
    amount: float
    type: str
    category: str
    date: datetime
    notes: Optional[str] = None

class RecordUpdate(BaseModel):
    amount: Optional[float] = None
    type: Optional[str] = None
    category: Optional[str] = None
    date: Optional[datetime] = None
    notes: Optional[str] = None

@router.post("/records", response_model=FinancialRecord)
async def create_record(
    record: RecordCreate,
    current_user: dict = Depends(require_admin),
    service: RecordService = Depends(get_record_service)
):
    return await service.create_record(record.dict(), current_user["user_id"])

@router.get("/records", response_model=list[FinancialRecord])
async def get_records(
    date_from: Optional[datetime] = Query(None),
    date_to: Optional[datetime] = Query(None),
    category: Optional[str] = Query(None),
    type: Optional[str] = Query(None),
    current_user: dict = Depends(require_viewer),
    service: RecordService = Depends(get_record_service)
):
    filters = {}
    if date_from:
        filters["date_from"] = date_from
    if date_to:
        filters["date_to"] = date_to
    if category:
        filters["category"] = category
    if type:
        filters["type"] = type
    return await service.get_records(filters)

@router.patch("/records/{record_id}", response_model=FinancialRecord)
async def update_record(
    record_id: str,
    record: RecordUpdate,
    current_user: dict = Depends(require_admin),
    service: RecordService = Depends(get_record_service)
):
    updated = await service.update_record(record_id, record.dict(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Record not found")
    return updated

@router.delete("/records/{record_id}")
async def delete_record(
    record_id: str,
    current_user: dict = Depends(require_admin),
    service: RecordService = Depends(get_record_service)
):
    if not await service.delete_record(record_id):
        raise HTTPException(status_code=404, detail="Record not found")
    return {"message": "Record deleted"}