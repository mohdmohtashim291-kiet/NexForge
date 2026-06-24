import chromadb


client = chromadb.PersistentClient(
    path="chroma_db"
)


collection = client.get_or_create_collection(
    name="documents"
)


def store_document(name, text, embedding, tags):

    collection.add(
        ids=[name],
        documents=[text],
        embeddings=[embedding],
        metadatas=[
            {
                "tags": str(tags)
            }
        ]
    )


def get_collection():

    return collection