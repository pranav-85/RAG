from langchain.embeddings import HuggingFaceEmbeddings

def embed_documents(documents):
    embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-large-en")
    texts = [doc.page_content for doc in documents]

    # Embed the text
    embeddings = embedding_model.embed_documents(texts)
    return embeddings

def embed_query(query):
    embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-large-en")
    
    # Embed the query
    query_embedding = embedding_model.embed_query(query)
    return query_embedding