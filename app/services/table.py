"""
Business logic for table operations
This service would typically interact with PostgreSQL
"""
from app.schemas.table import TableResponse
from app.mock_data.data_store import get_table_by_id
from fastapi import HTTPException


class TableService:
    """Service for handling table-related business logic"""
    
    async def get_table(self, table_id: str, project_id: str) -> TableResponse:
        """
        Get table contents by table_id for a specific project
        
        In production, this would query PostgreSQL
        """
        table_data = get_table_by_id(table_id, project_id)
        
        if not table_data:
            raise HTTPException(
                status_code=404,
                detail=f"Table {table_id} not found for project {project_id}"
            )
        
        return TableResponse(
            table_id=table_data["table_id"],
            columns=table_data["columns"],
            rows=table_data["rows"]
        )


# Global service instance
table_service = TableService()
