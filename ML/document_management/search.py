from vector_store import get_collection
from embeddings import create_embedding



def search_documents(query):

    collection = get_collection()

    query_vector = create_embedding(query)


    result = collection.query(

        query_embeddings=[
            query_vector
        ],

        n_results=3
    )


    return result