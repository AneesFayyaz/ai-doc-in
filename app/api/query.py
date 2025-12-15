from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.orchestrator.controller import DocumentOrchestrator

router = APIRouter()
orchestrator = DocumentOrchestrator()


class QueryRequest(BaseModel):
    document_id: str
    question: str


@router.post("/query")
def query_document(payload: QueryRequest):
    try:
        answer = orchestrator.answer_question(
            payload.document_id,
            payload.question
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {"answer": answer}
