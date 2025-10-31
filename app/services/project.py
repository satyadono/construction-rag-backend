"""
Business logic for project operations
This service would typically interact with PostgreSQL and Qdrant
"""
from typing import List, Dict
from app.schemas.project import ProjectSummary, TableSummary
from app.mock_data.data_store import (
    get_project_data,
    get_project_tables,
    get_project_entities
)


class ProjectService:
    """Service for handling project-related business logic"""
    
    async def get_all_projects(self) -> List[ProjectSummary]:
        """
        Get all available projects for discovery
        
        In production, this would query PostgreSQL for all projects
        the user has access to
        """
        from app.mock_data.data_store import get_all_projects_data
        
        projects_data = get_all_projects_data()
        
        return [ProjectSummary(
            project_id=project["project_id"],
            name=project["name"],
            location=project["location"],
            status=project["status"],
            num_tables=project["num_tables"],
            num_entities=project["num_entities"]
        ) for project in projects_data]
    
    async def get_project_tables(self, project_id: str) -> List[TableSummary]:
        """
        Get all tables for a specific project
        
        In production, this would query PostgreSQL
        """
        tables = get_project_tables(project_id)
        return [
            TableSummary(
                table_id=table["table_id"],
                name=table["name"],
                num_rows=table["num_rows"]
            )
            for table in tables
        ]
    
    async def get_project_entities(self, project_id: str) -> Dict[str, List[str]]:
        """
        Get all entities for a specific project
        
        In production, this would query PostgreSQL
        """
        return get_project_entities(project_id)


# Global service instance
project_service = ProjectService()
