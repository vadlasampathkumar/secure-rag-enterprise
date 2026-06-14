import pinecone

def retrieve(query_vector, top_k=5):
    index = pinecone.Index("secure-rag")
    return index.query(vector=query_vector, top_k=top_k, include_metadata=True)["matches"]
