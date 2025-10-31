"""
Pydantic schemas for chat-related requests and responses
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from app.schemas.common import Reference
from pydantic import RootModel

class ChatRequest(BaseModel):
    """Request schema for POST /chat endpoint"""
    chat_id: Optional[str] = Field(default="", description="Chat session ID. Leave empty to create new chat.")
    query: str = Field(..., description="User query about the project")
    
    class Config:
        json_schema_extra = {
            "example": {
                "chat_id": "xyz456",
                "query": "What are the items required for the foundation stage?"
            }
        }


class ChatResponse(BaseModel):
    """Response schema for POST /chat endpoint"""
    chat_id: str = Field(..., description="Chat session ID")
    answer: str = Field(..., description="AI-generated answer")
    references: List[Reference] = Field(default=[], description="References supporting the answer")
    
    class Config:
        json_schema_extra = {
            "example": {
                "chat_id": "xyz456",
                "answer": "The foundation stage requires cement, steel bars, and gravel as per BOQ table 3.2.",
                "references": [
                    {"table_id": "table_3_2", "source": "BOQ.pdf"},
                    {"entity_type": "Company", "value": "XYZ Constructions"}
                ]
            }
        }


class ChatHistoryItem(BaseModel):
    """Single chat history item"""
    query: str
    answer: str
    references: List[Reference] = []




class ChatHistoryResponse(RootModel[list[ChatHistoryItem]]):
    """Response schema for GET /chat/history/{chat_id}"""
    
    # To add example data for docs: Set `model_config` as a class variable.
    model_config = {
        "json_schema_extra": {
            "example": [
                {
                    "query": "What are the items required?",
                    "answer": "Cement, steel, and sand.",
                    "references": []
                },
                {
                    "query": "Who is the contractor?",
                    "answer": "The contractor is ABC Infra Ltd.",
                    "references": []
                }
            ]
        }
    }
