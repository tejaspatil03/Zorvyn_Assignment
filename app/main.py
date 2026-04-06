from fastapi import FastAPI, Request, HTTPException, status
from fastapi.responses import JSONResponse
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models.user import User
from app.models.financial_record import FinancialRecord
from app.api.records import router as records_router
from app.api.dashboard import router as dashboard_router
from app.api.health import router as health_router
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    try:
        client = AsyncIOMotorClient("mongodb://localhost:27017")
        await init_beanie(database=client.finance_db, document_models=[User, FinancialRecord])
        app.state.db_client = client
        print("Database connected successfully")
    except Exception as e:
        print(f"Database connection failed: {e}")
        app.state.db_client = None
    yield
    # Shutdown
    if hasattr(app.state, 'db_client') and app.state.db_client:
        app.state.db_client.close()

app = FastAPI(lifespan=lifespan)

# Include routers
app.include_router(records_router)
app.include_router(dashboard_router)
app.include_router(health_router)

# Global exception handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    if exc.status_code == 404:
        return JSONResponse(status_code=404, content={"detail": "Not Found"})
    elif exc.status_code == 403:
        return JSONResponse(status_code=403, content={"detail": "Forbidden"})
    elif exc.status_code == 400:
        return JSONResponse(status_code=400, content={"detail": "Bad Request"})
    else:
        return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})