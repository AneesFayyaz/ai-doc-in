from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.file_service import save_file
from app.db.database import SessionLocal, Document, init_db
from app.orchestrator.controller import DocumentOrchestrator

router = APIRouter()
orchestrator = DocumentOrchestrator()

init_db()


@router.post("/upload")
def upload_document(file: UploadFile = File(...)):
    try:
        document_id, file_path = save_file(file)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    db = SessionLocal()
    doc = Document(
        id=document_id,
        filename=file.filename,
        file_path=file_path
    )
    db.add(doc)
    db.commit()
    db.close()

    #Orchestration happens here
    orchestrator.process_document(document_id)

    return {
        "document_id": document_id,
        "message": "Document uploaded and indexed successfully"
    }
