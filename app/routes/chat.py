from fastapi import APIRouter, HTTPException
from app.services.rag_service import rag_pipeline

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.get('')
def chat(message: str, session_id: str):

    if not message:
        raise HTTPException(status_code=400, detail="Message is required")
    
    result = rag_pipeline(message, session_id)

    if not result:
        raise HTTPException(status_code=400, detail="Fail to generate response")
    
    return {
        "message": result
    }