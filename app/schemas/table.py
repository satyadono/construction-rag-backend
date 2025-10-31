"""
Pydantic schemas for table-related requests and responses
"""
from pydantic import BaseModel, Field
from typing import List, Dict, Any


class TableResponse(BaseModel):
    """Response schema for GET /table/{table_id}"""
    table_id: str = Field(..., description="Table identifier")
    columns: List[str] = Field(..., description="Column names")
    rows: List[Dict[str, str]] = Field(..., description="Table rows as list of dictionaries")
    
    class Config:
        json_schema_extra = {
            "example": {
                "table_id": "table_2",
                "columns": ["Item", "Quantity", "Unit", "Rate"],
                "rows": [
                    {"Item": "Cement", "Quantity": "500", "Unit": "Bags", "Rate": "₹350"},
                    {"Item": "Steel Bars", "Quantity": "1000", "Unit": "Kg", "Rate": "₹75"}
                ]
            }
        }
