"""
Project endpoints for listing projects, tables, and entities
"""
from fastapi import APIRouter, Depends, HTTPException
from typing import List, Dict

from app.schemas.project import ProjectSummary, TableSummary
from app.services.project import ProjectService
from app.core.dependencies import get_project_service, get_project_id

router = APIRouter()


@router.get("/projects", response_model=List[ProjectSummary], tags=["Projects"])
async def list_projects(
    service: ProjectService = Depends(get_project_service)
) -> List[ProjectSummary]:
    """
    List all available projects with metadata and summary.
    
    This endpoint does not require any headers and returns all discoverable projects.
    Use the returned project IDs in subsequent API calls that require X-PROJECT-ID header.
    
    Returns a list of all projects with their basic information.
    """
    return await service.get_all_projects()


@router.get("/project/{project_id}/tables", response_model=List[TableSummary], tags=["Projects"])
async def get_project_tables(
    project_id: str,
    validated_project_id: str = Depends(get_project_id),
    service: ProjectService = Depends(get_project_service)
) -> List[TableSummary]:
    """
    Fetch all tables associated with a project.
    
    - **project_id**: The project identifier (must match X-PROJECT-ID header)
    
    Returns a list of table summaries for the project.
    """
    # Ensure URL project_id matches header project_id
    if project_id != validated_project_id:
        raise HTTPException(
            status_code=400,
            detail="Project ID in URL must match X-PROJECT-ID header"
        )
    
    return await service.get_project_tables(validated_project_id)


@router.get("/project/{project_id}/entities", response_model=Dict[str, List[str]], tags=["Projects"])
async def get_project_entities(
    project_id: str,
    validated_project_id: str = Depends(get_project_id),
    service: ProjectService = Depends(get_project_service)
) -> Dict[str, List[str]]:
    """
    Retrieve extracted entities like company names, contractor info, or people related to the project.
    
    - **project_id**: The project identifier (must match X-PROJECT-ID header)
    
    Returns a dictionary of entity types and their values.
    """
    # Ensure URL project_id matches header project_id
    if project_id != validated_project_id:
        raise HTTPException(
            status_code=400,
            detail="Project ID in URL must match X-PROJECT-ID header"
        )
    
    return await service.get_project_entities(validated_project_id)
