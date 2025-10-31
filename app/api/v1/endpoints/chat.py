"""
Chat endpoints for RAG-based Q&A
"""
from fastapi import APIRouter, Depends
from typing import List

from app.schemas.chat import ChatRequest, ChatResponse, ChatHistoryItem
from app.services.chat import ChatService
from app.core.dependencies import get_chat_service, get_project_id

router = APIRouter()


@router.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def create_chat(
    request: ChatRequest,
    project_id: str = Depends(get_project_id),
    service: ChatService = Depends(get_chat_service)
) -> ChatResponse:
    """
    Send a user query to the system for a given project, get an AI-generated answer.
    
    Requires X-PROJECT-ID header for project context.
    
    - **chat_id**: Chat session ID (leave empty to create new chat)
    - **query**: User query about the project
    
    Returns the AI-generated answer with references.
    """
    return await service.process_chat_query(request, project_id)


@router.get("/chat/history/{chat_id}", response_model=List[ChatHistoryItem], tags=["Chat"])
async def get_chat_history(
    chat_id: str,
    project_id: str = Depends(get_project_id),
    service: ChatService = Depends(get_chat_service)
) -> List[ChatHistoryItem]:
    """
    Retrieve chat history for a given conversation.
    
    Requires X-PROJECT-ID header for project context.
    
    - **chat_id**: The chat session identifier
    
    Returns a list of all queries and answers in the conversation.
    """
    return await service.get_chat_history(chat_id, project_id)
