"""
GCC Wealth Platform Backend
============================

FastAPI application with simplified auth for demo purposes.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


# =============================================================================
# Lifespan
# =============================================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting GCC Wealth Platform Backend")
    logger.info(f"Environment: {settings.ENVIRONMENT}")
    yield
    logger.info("👋 Shutting down GCC Wealth Platform Backend")


# =============================================================================
# App
# =============================================================================

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Read-only fictional portfolio sandbox; no live banking, trades or advice",
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None,
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


# No credentials, private sessions, or mutating financial routes in this sandbox.
@app.post("/api/v1/auth/login", tags=["Sandbox"])
@app.post("/api/v1/auth/refresh", tags=["Sandbox"])
@app.post("/api/v1/auth/logout", tags=["Sandbox"])
@app.get("/api/v1/auth/me", tags=["Sandbox"])
async def auth_unavailable():
    raise HTTPException(status_code=403, detail={"code": "SANDBOX_ONLY", "message": "No real authentication or account access is available."})


@app.middleware("http")
async def sandbox_boundary(request, call_next):
    if request.method not in {"GET", "HEAD", "OPTIONS"}:
        return JSONResponse(status_code=403, content={"code": "SANDBOX_READ_ONLY", "message": "No credentials, financial transactions or writes are accepted."}, headers={"Cache-Control": "no-store"})
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Data-Mode"] = "synthetic-sandbox"
    return response


SAMPLE = {"data_mode": "synthetic", "live_data": False, "as_of": "2026-01-30", "freshness": "not_live"}


# =============================================================================
# Health Endpoints
# =============================================================================

@app.get("/", tags=["Health"])
async def root():
    return {"service": settings.APP_NAME, "version": "1.0.0", "status": "running", **SAMPLE}


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy", "environment": settings.ENVIRONMENT, **SAMPLE}


# =============================================================================
# Mock Data
# =============================================================================

MOCK_BANKS = [
    {"id": "fab-001", "name": "First Abu Dhabi Bank", "slug": "fab", "country": "AE",
     "branding": {"primary_color": "#00A651", "secondary_color": "#003366", "app_name": "FAB Wealth"},
     "features": {"sharia_products": True, "zakat_calculator": True}},
    {"id": "hsbc-001", "name": "HSBC Middle East", "slug": "hsbc", "country": "AE",
     "branding": {"primary_color": "#DB0011", "secondary_color": "#2E2E2E", "app_name": "HSBC Wealth"},
     "features": {"sharia_products": False, "zakat_calculator": False}},
    {"id": "rajhi-001", "name": "Al Rajhi Bank", "slug": "rajhi", "country": "SA",
     "branding": {"primary_color": "#004B87", "secondary_color": "#00A0DF", "app_name": "Al Rajhi Wealth"},
     "features": {"sharia_products": True, "zakat_calculator": True}},
]

MOCK_GOALS = [
    {"id": "goal-001", "name": "Retirement at 55", "type": "retirement", "target_amount": 1000000, 
     "current_amount": 680000, "progress": 68, "status": "active"},
    {"id": "goal-002", "name": "Children's Education", "type": "education", "target_amount": 200000,
     "current_amount": 95000, "progress": 47.5, "status": "active"},
]


# =============================================================================
# Data Endpoints
# =============================================================================

@app.get("/api/v1/banks", tags=["Banks"])
async def list_banks():
    return {**SAMPLE, "data": MOCK_BANKS, "total": len(MOCK_BANKS)}


@app.get("/api/v1/banks/{bank_slug}", tags=["Banks"])
async def get_bank(bank_slug: str):
    for bank in MOCK_BANKS:
        if bank["slug"] == bank_slug:
            return {**SAMPLE, **bank}
    return JSONResponse(status_code=404, content={"code": "BANK_NOT_FOUND", "message": f"Bank '{bank_slug}' not found"})


@app.get("/api/v1/portfolio/summary", tags=["Portfolio"])
async def get_portfolio_summary():
    return {
        **SAMPLE, "total_aum": 575000, "currency": "USD", "change_24h": 2.5, "change_7d": 4.2,
        "accounts": [
            {"type": "savings", "balance": 125000, "currency": "USD", "percentage": 21.7},
            {"type": "investment", "balance": 450000, "currency": "USD", "percentage": 78.3}
        ],
        "allocation": {"equity": 45, "fixed_income": 30, "real_estate": 15, "cash": 10}
    }


@app.get("/api/v1/goals", tags=["Goals"])
async def list_goals():
    return {**SAMPLE, "data": MOCK_GOALS, "total": len(MOCK_GOALS), "summary": {"total_target": 1200000, "overall_progress": 64.6}}


@app.get("/api/v1/tax/reports", tags=["Tax"])
async def get_tax_reports():
    return {
        **SAMPLE, "reports": [
            {"type": "fatca", "name": "FATCA Report 2025", "status": "sample_only", "deadline": "2026-03-31"},
            {"type": "crs", "name": "CRS Report 2025", "status": "sample_only", "deadline": "2026-06-30"}
        ],
        "zakat": {"enabled": True, "zakatable_wealth": 575000, "illustrative_amount": 14375, "nisab_threshold": 5500}
    }


@app.get("/api/v1/analytics/overview", tags=["Analytics"])
async def get_analytics_overview():
    return {
        **SAMPLE, "total_users": 15420, "total_aum": 2500000000, "active_banks": 3,
        "monthly_revenue": 125000, "user_growth": 12.5, "aum_growth": 8.3
    }


logger.info("✅ GCC Wealth Platform Backend initialized")
