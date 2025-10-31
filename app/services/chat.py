"""
Business logic for chat operations
This service would typically interact with Qdrant for RAG and PostgreSQL for chat history
"""
from typing import List
import uuid
from app.schemas.chat import ChatRequest, ChatResponse, ChatHistoryItem
from app.schemas.common import Reference
from app.mock_data.data_store import (
    get_chat_response,
    get_chat_history,
    store_chat_message
)


class ChatService:
    """Service for handling chat-related business logic"""
    
    async def process_chat_query(self, request: ChatRequest, project_id: str) -> ChatResponse:
        """
        Process a chat query using RAG for a specific project
        
        In production, this would:
        1. Query Qdrant for relevant context
        2. Send to LLM for response generation
        3. Store in PostgreSQL
        """
        # Generate or use existing chat_id
        chat_id = request.chat_id if request.chat_id else str(uuid.uuid4())
        
        # Get context-aware response from data store
        response_data = get_chat_response(request.query, project_id)
        
        # Convert references to proper schema objects
        references = []
        for ref in response_data.get("references", []):
            references.append(Reference(**ref))
        
        # Store in history
        store_chat_message(
            chat_id=chat_id,
            query=request.query,
            answer=response_data["answer"],
            references=response_data.get("references", []),
            project_id=project_id
        )
        
        return ChatResponse(
            chat_id=chat_id,
            answer=response_data["answer"],
            references=references
        )
    
    async def get_chat_history(self, chat_id: str, project_id: str) -> List[ChatHistoryItem]:
        """
        Retrieve chat history for a given chat_id and project
        
        In production, this would query PostgreSQL
        """
        history = get_chat_history(chat_id, project_id)
        
        return [
            ChatHistoryItem(
                query=item["query"],
                answer=item["answer"],
                references=[Reference(**ref) for ref in item.get("references", [])]
            )
            for item in history
        ]


# Global service instance
chat_service = ChatService()
