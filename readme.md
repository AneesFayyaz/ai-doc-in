# AI Document Intelligence Backend

## Overview
This project implements a **mini AI-powered document intelligence backend** that demonstrates multi-agent workflows, AI integrations, REST APIs, and backend system design.

The system allows users to:
- Upload PDF or image documents
- Extract and process text using AI agents
- Store vectorized knowledge locally
- Ask questions grounded strictly in the uploaded document content

The focus of this implementation is **clarity, clean architecture, and explainability**, rather than UI or over-engineering.

---

## High-Level Architecture

```
Client
  |
  v
FastAPI (API Layer)
  |
  v
Orchestrator (Controller)
  ├── Ingestion Agent
  ├── Indexing Agent
  └── QA Agent
  |
  v
Local Storage (Files + FAISS Vectors + SQLite Metadata)
```

### Key Principles
- Clear separation of concerns
- Explicit orchestration (no hidden agent magic)
- Deterministic, API-friendly workflows
- Local-first storage for simplicity

---

## Agent Responsibilities

### 1. Ingestion Agent
**Purpose:** Extract clean text from uploaded documents

**Responsibilities:**
- PDF parsing using `pdfplumber`
- Image OCR using `pytesseract`
- Basic text normalization

This agent is intentionally isolated to handle format-specific and error-prone extraction logic.

---

### 2. Indexing Agent
**Purpose:** Convert extracted text into searchable vector knowledge

**Responsibilities:**
- Chunk text using `RecursiveCharacterTextSplitter`
- Generate embeddings using OpenAI embedding models
- Store vectors locally using FAISS

**Embedding Model:** `text-embedding-3-small`

Embeddings are created **once at upload time** and reused during querying.

---

### 3. QA Agent
**Purpose:** Answer user questions using document-grounded context

**Responsibilities:**
- Retrieve relevant chunks from FAISS
- Build a constrained prompt using retrieved context
- Generate answers using OpenAI chat models

**LLM Model:** `gpt-4o-mini`

The prompt enforces strict grounding to avoid hallucinations.

---

## Orchestration Layer

The orchestrator is the **single control point** for agent coordination.

### Upload Flow
```
API → File Service → DB
    → Orchestrator
        → Ingestion Agent
        → Indexing Agent
```

### Query Flow
```
API → Orchestrator
    → QA Agent
        → FAISS Retrieval
        → OpenAI Answer Generation
```

Agents never communicate directly with each other.

---

## API Endpoints

### 1. Upload Document
```
POST /documents/upload
```
**Description:** Uploads a document, extracts text, and indexes it

**Response:**
```json
{
  "document_id": "uuid",
  "message": "Document uploaded and indexed successfully"
}
```

---

### 2. Ask Question
```
POST /documents/query
```
**Request Body:**
```json
{
  "document_id": "uuid",
  "question": "Your question here"
}
```

**Response:**
```json
{
  "answer": "Grounded answer based on document content"
}
```

---

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Environment Variables
Create a `.env` file:
```env
OPENAI_API_KEY=your_openai_api_key
DATABASE_URL=your_db_url
embed_model=your_embedding_model
llm_model=your_llm_model
```

### 3. Run the Application
```bash
uvicorn app.main:app --reload
```

Open Swagger UI:
```
http://127.0.0.1:8000/docs
```

---

## Sample API Calls

### Upload
```bash
curl -X POST "http://127.0.0.1:8000/documents/upload" \
  -F "file=@sample.pdf"
```

### Query
```bash
curl -X POST "http://127.0.0.1:8000/documents/query" \
  -H "Content-Type: application/json" \
  -d '{
    "document_id": "<DOC_ID>",
    "question": "What is this document about?"
  }'
```

---

## Design Trade-offs

- **FAISS (local)** was chosen over managed vector DBs for simplicity and offline execution
- **Synchronous processing** improves explainability and determinism
- **One FAISS index per document** simplifies isolation at the cost of cross-document querying
- **Explicit orchestration** preferred over autonomous agent frameworks

---

## Future Improvements

- Background processing (Celery / async workers)
- Multi-document querying
- Chunk-level metadata filtering
- Authentication & rate limiting
- Caching frequent queries
- Dockerization for deployment

---

## Notes on Framework Choices

Agentic frameworks such as CrewAI were evaluated but not used to keep orchestration explicit, deterministic, and easy to reason about in an API-driven backend.

---


