import os
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from app.utils.config import VECTOR_DIR, OPENAI_API_KEY

os.makedirs(VECTOR_DIR, exist_ok=True)


class VectorService:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(api_key=OPENAI_API_KEY)

    def save(self, texts: list[str], metadatas: list[dict], index_name: str):
        vectorstore = FAISS.from_texts(
            texts=texts,
            embedding=self.embeddings,
            metadatas=metadatas
        )
        vectorstore.save_local(os.path.join(VECTOR_DIR, index_name))

    def load(self, index_name: str) -> FAISS:
        return FAISS.load_local(
            os.path.join(VECTOR_DIR, index_name),
            self.embeddings,
            allow_dangerous_deserialization=True
        )
