import chromadb
from app.services.embedding import embed_text

client = chromadb.Client()
collection = client.get_or_create_collection(name="documents")

def retrieve_context(query: str, top_k: int = 3):
    query_embedding = embed_text(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    documents = results.get("documents", [[]])[0]
    return "\n".join(documents)