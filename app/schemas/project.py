"""
Pydantic schemas for project-related requests and responses
"""
from pydantic import BaseModel, Field
from typing import List, Dict
from pydantic import RootModel

class ProjectSummary(BaseModel):
    """Summary information for a single project"""
    project_id: str = Field(..., description="Unique project identifier")
    name: str = Field(..., description="Project name")
    location: str = Field(..., description="Project location")
    status: str = Field(..., description="Project status")
    num_tables: int = Field(..., description="Number of tables in project")
    num_entities: int = Field(..., description="Number of entities extracted")
    
    class Config:
        json_schema_extra = {
            "example": {
                "project_id": "abc123",
                "name": "Metro Line 4 - Phase 2",
                "location": "Mumbai",
                "status": "In Progress",
                "num_tables": 12,
                "num_entities": 43
            }
        }


class ProjectListResponse(RootModel[list[ProjectSummary]]):
    """Response schema for GET /projects"""
    
    
    class Config:
        json_schema_extra = {
            "example": [
                {
                    "project_id": "abc123",
                    "name": "Metro Line 4 - Phase 2",
                    "location": "Mumbai",
                    "status": "In Progress",
                    "num_tables": 12,
                    "num_entities": 43
                }
            ]
        }


class TableSummary(BaseModel):
    """Summary of a table in a project"""
    table_id: str
    name: str
    num_rows: int
    
    class Config:
        json_schema_extra = {
            "example": {
                "table_id": "table_1",
                "name": "BOQ Summary",
                "num_rows": 54
            }
        }


class ProjectTablesResponse(RootModel[list[TableSummary]]):
    """Response schema for GET /project/{project_id}/tables"""
    
    class Config:
        json_schema_extra = {
            "example": [
                {"table_id": "table_1", "name": "BOQ Summary", "num_rows": 54},
                {"table_id": "table_2", "name": "Material Estimates", "num_rows": 120}
            ]
        }


class ProjectEntitiesResponse(RootModel[dict[str,list[str]]]):
    """Response schema for GET /project/{project_id}/entities"""
    
    class Config:
        json_schema_extra = {
            "example": {
                "Company": ["ABC Constructions", "XYZ Materials Ltd"],
                "Contractor": ["John Doe Construction"],
                "Location": ["Mumbai", "Navi Mumbai"]
            }
        }
