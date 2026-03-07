from sentence_transformers import SentenceTransformer
from app.db.vector_store import collection
import uuid

model = SentenceTransformer("all-MiniLM-L6-v2")


def chunk_text(text, chunk_size=200, overlap=50):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunk = words[i:i + chunk_size]
        chunks.append(" ".join(chunk))

    return chunks


def ingest_document(text: str):

    chunks = chunk_text(text)

    ids = []
    embeddings = []

    for chunk in chunks:
        embedding = model.encode(chunk).tolist()
        doc_id = str(uuid.uuid4())

        ids.append(doc_id)
        embeddings.append(embedding)

        collection.add(
            documents=[chunk],
            embeddings=[embedding],
            ids=[doc_id]
        )

    return {
        "message": "Document ingested successfully",
        "chunks_added": len(chunks)
    }