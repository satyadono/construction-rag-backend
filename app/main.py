"""
FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.v1.router import api_router
from app.schemas.common import HealthResponse

# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description="Construction RAG API for chatbot and data viewing",
    version="0.1.0",
    debug=settings.DEBUG
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include v1 API router
app.include_router(api_router, prefix="")


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Construction RAG API",
        "docs": "/docs",
        "version": "0.1.0"
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check() -> HealthResponse:
    """Health check endpoint for monitoring and deployment readiness"""
    return HealthResponse(
        status="healthy",
        environment=settings.ENVIRONMENT
    )


@app.on_event("startup")
async def startup_event():
    """Actions to perform on application startup"""
    print(f"Starting {settings.APP_NAME}")
    print(f"Environment: {settings.ENVIRONMENT}")
    print(f"Debug mode: {settings.DEBUG}")
    # In production, initialize DB connections here
    # await init_db()
    # await init_qdrant()


@app.on_event("shutdown")
async def shutdown_event():
    """Actions to perform on application shutdown"""
    print(f"Shutting down {settings.APP_NAME}")
    # In production, close DB connections here
    # await close_db()
    # await close_qdrant()
