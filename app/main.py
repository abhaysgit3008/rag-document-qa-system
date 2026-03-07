from fastapi import FastAPI
from app.routes import rag

app = FastAPI()

app.include_router(rag.router)

@app.get("/")
def health():
    return {"status": "RAG system running"}