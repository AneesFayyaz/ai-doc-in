from langchain.text_splitter import RecursiveCharacterTextSplitter
from app.services.vector_service import VectorService


class IndexingAgent:

    def __init__(self):
        self.vector_service = VectorService()
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

    def index(self, text: str, document_id: str):
        chunks = self.splitter.split_text(text)

        metadatas = [
            {"document_id": document_id, "chunk_id": i}
            for i in range(len(chunks))
        ]

        self.vector_service.save(
            texts=chunks,
            metadatas=metadatas,
            index_name=document_id
        )
