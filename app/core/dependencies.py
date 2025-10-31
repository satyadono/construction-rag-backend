"""
Dependency injection functions for FastAPI
"""
from typing import Generator
from fastapi import Header, HTTPException
from app.services.chat import chat_service, ChatService
from app.services.project import project_service, ProjectService
from app.services.table import table_service, TableService


# Chat service dependency
def get_chat_service() -> ChatService:
    """Dependency to get chat service instance"""
    return chat_service


# Project service dependency
def get_project_service() -> ProjectService:
    """Dependency to get project service instance"""
    return project_service


# Table service dependency
def get_table_service() -> TableService:
    """Dependency to get table service instance"""
    return table_service


# Project header validation dependency
def get_project_id(x_project_id: str = Header(alias="X-PROJECT-ID")) -> str:
    """
    Validate and extract the X-PROJECT-ID header
    
    Args:
        x_project_id: The project ID from the X-PROJECT-ID header
        
    Returns:
        str: The validated project ID
        
    Raises:
        HTTPException: If the project ID is invalid
    """
    # For now, we only support the single project from the specification
    valid_project_id = "202500368031"
    
    if not x_project_id:
        raise HTTPException(
            status_code=400,
            detail="Missing X-PROJECT-ID header"
        )
    
    if x_project_id != valid_project_id:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid X-PROJECT-ID header. Expected: {valid_project_id}"
        )
    
    return x_project_id


# Database dependencies would go here in production
# For example:
# def get_db() -> Generator:
#     """Get database session"""
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
