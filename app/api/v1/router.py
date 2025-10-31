"""
Main v1 router that aggregates all v1 endpoints
"""
from fastapi import APIRouter

from app.api.v1.endpoints import chat, projects, tables, documents

# Create v1 router
api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(chat.router, prefix="", tags=["Chat"])
api_router.include_router(projects.router, prefix="", tags=["Projects"])
api_router.include_router(tables.router, prefix="", tags=["Tables"])
api_router.include_router(documents.router, prefix="", tags=["Documents"])
