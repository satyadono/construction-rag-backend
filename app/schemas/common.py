"""
Common Pydantic schemas used across multiple endpoints
"""
from pydantic import BaseModel
from typing import Optional, Dict, Any


class Reference(BaseModel):
    """Reference to a table or entity in the response"""
    table_id: Optional[str] = None
    source: Optional[str] = None
    entity_type: Optional[str] = None
    value: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "examples": [
                {"table_id": "table_3_2", "source": "BOQ.pdf"},
                {"entity_type": "Company", "value": "XYZ Constructions"}
            ]
        }


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    environment: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "environment": "development"
            }
        }
