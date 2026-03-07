from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel

from app.services.ingestion import ingest_document
from app.services.retrieval import retrieve_context
from app.services.generation import generate_answer
from app.utils.pdf_loader import load_pdf

router = APIRouter()


# Request schema
class QueryRequest(BaseModel):
    query: str


# PDF Upload Endpoint
@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    
    text = load_pdf(file)

    ingest_document(text)

    return {"message": "PDF uploaded and indexed successfully"}


# Query Endpoint
@router.post("/query")
def query_rag(request: QueryRequest):

    query = request.query

    # retrieve relevant chunks
    context = retrieve_context(query)

    # generate answer
    answer = generate_answer(context, query)

    return {
        "query": query,
        "answer": answer
    }