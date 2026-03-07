from app.services.embedding import embed_text
import chromadb

client = chromadb.Client()
collection = client.get_or_create_collection(name="documents")

def ingest_documents(documents: list[str]):
    embeddings = [embed_text(doc) for doc in documents]
    ids = [f"doc_{i}" for i in range(len(documents))]

    collection.add(
        documents=documents,
        embeddings=embeddings,
        ids=ids
    )