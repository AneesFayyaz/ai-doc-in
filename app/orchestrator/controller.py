from app.agents.ingestion_agent import IngestionAgent
from app.agents.indexing_agent import IndexingAgent
from app.agents.qa_agent import QAAgent
from app.db.database import SessionLocal, Document


class DocumentOrchestrator:

    def __init__(self):
        self.ingestion_agent = IngestionAgent()
        self.indexing_agent = IndexingAgent()
        self.qa_agent = QAAgent()

    def process_document(self, document_id: str):
        db = SessionLocal()
        document = db.query(Document).filter(Document.id == document_id).first()
        db.close()

        if not document:
            raise ValueError("Document not found")

        # Step 1: Ingest
        text = self.ingestion_agent.extract_text(document.file_path)

        # Step 2: Index
        self.indexing_agent.index(text, document_id)

    def answer_question(self, document_id: str, question: str) -> str:
        return self.qa_agent.answer(document_id, question)
