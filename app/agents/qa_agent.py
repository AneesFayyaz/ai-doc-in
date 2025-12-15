from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from app.services.vector_service import VectorService
from app.utils.config import OPENAI_API_KEY, llm_model


class QAAgent:

    def __init__(self):
        self.vector_service = VectorService()
        self.llm = ChatOpenAI(
            api_key=OPENAI_API_KEY,
            model=llm_model,
            temperature=0
        )

        self.prompt = PromptTemplate(
            template="""
            You are an AI assistant answering questions strictly based on the provided context.

            Context:
            {context}

            Question:
            {question}

            If the answer is not present in the context, say:
            "I don't have enough information in the document to answer this."
            """,
            input_variables=["context", "question"]
        )

    def answer(self, document_id: str, question: str) -> str:
        vectorstore = self.vector_service.load(document_id)

        docs = vectorstore.similarity_search(question, k=4)
        context = "\n".join([doc.page_content for doc in docs])

        response = self.llm.invoke(
            self.prompt.format(
                context=context,
                question=question
            )
        )

        return response.content
