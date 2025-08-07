from core.embed import embed_query
from core.database import retrieve

def test_retrieve():
    query = "Sample query text"
    query_embedding = embed_query(query)
    results = retrieve(query_embedding)

    print("Retrieved results:", results)

if __name__ == "__main__":
    test_retrieve()