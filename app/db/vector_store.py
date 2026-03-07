import chromadb

# create chroma client
client = chromadb.Client()

# create collection
collection = client.get_or_create_collection(
    name="documents"
)