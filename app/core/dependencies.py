from fastapi import Request, HTTPException
from app.services.record_service import RecordService
from app.services.user_service import UserService

def get_record_service(request: Request) -> RecordService:
    if request.app.state.db_client is None:
        raise HTTPException(status_code=500, detail="Database not available")
    return RecordService(request.app.state.db_client)

def get_user_service(request: Request) -> UserService:
    if request.app.state.db_client is None:
        raise HTTPException(status_code=500, detail="Database not available")
    return UserService(request.app.state.db_client)