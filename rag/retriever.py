from rag.vector_store import collection

def retrieve(query):
    results = collection.query(query_texts=[query], n_results=3)
    return str(results["documents"])