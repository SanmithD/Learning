from fastapi import APIRouter
from app.services.ingest_service import ingest_text, ingest_pdf

router = APIRouter(prefix='/ingest', tags=["Ingest"])

@router.post("/")
def ingest(text: str):

    doc_id = ingest_text(text)

    return {
        "message": "Document Saved",
        "id": doc_id
    }

@router.post("/pdf")
def ingest_pdf_text(file_path: str):

    result = ingest_pdf(file_path)

    return {
        "message": "document read",
        "result": result
    }