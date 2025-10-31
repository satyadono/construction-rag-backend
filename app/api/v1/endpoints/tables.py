"""
Table endpoints for fetching table contents
"""
from fastapi import APIRouter, Depends

from app.schemas.table import TableResponse
from app.services.table import TableService
from app.core.dependencies import get_table_service, get_project_id

router = APIRouter()


@router.get("/table/{table_id}", response_model=TableResponse, tags=["Tables"])
async def get_table(
    table_id: str,
    project_id: str = Depends(get_project_id),
    service: TableService = Depends(get_table_service)
) -> TableResponse:
    """
    Fetch the contents of a specific table, already formatted for UI display.
    
    Requires X-PROJECT-ID header for project context.
    
    - **table_id**: The table identifier
    
    Returns the table with columns and rows ready for display.
    """
    return await service.get_table(table_id, project_id)
