from fastapi import FastAPI
from app.api import upload, query

app = FastAPI(title="AI Document Intelligence API")

app.include_router(upload.router, prefix="/documents", tags=["Documents"])
app.include_router(query.router, prefix="/documents", tags=["Documents"])

@app.get("/")
def health_check():
    return {"status": "OK"}
