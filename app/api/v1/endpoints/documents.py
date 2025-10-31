"""
Document endpoints for retrieving PDF files
"""
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
import os

from app.core.dependencies import get_project_id

router = APIRouter()


@router.get("/project/{project_id}/documents/{document_id}", tags=["Documents"])
async def get_document(
    project_id: str,
    document_id: str,
    validated_project_id: str = Depends(get_project_id)
):
    """
    Retrieve a PDF document for the specified project and document ID.
    
    - **project_id**: The project identifier (must match X-PROJECT-ID header)
    - **document_id**: The document identifier
    
    Returns the PDF file for frontend display.
    """
    # Ensure URL project_id matches header project_id
    if project_id != validated_project_id:
        raise HTTPException(
            status_code=400,
            detail="Project ID in URL must match X-PROJECT-ID header"
        )
    
    # For this implementation, always return test.pdf regardless of document_id
    pdf_path = os.path.join("app", "mock_data", "test.pdf")
    
    # Check if file exists
    if not os.path.exists(pdf_path):
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )
    
    # Return the PDF file with appropriate headers for browser display
    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename=f"document_{document_id}.pdf"
    )
