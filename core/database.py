import requests
from dotenv import load_dotenv
import os
import json

# Load environment variables from .env file
load_dotenv()

headers = {
    "Authorization": f"Bearer {os.getenv('API_KEY')}",
    "Accept": "application/json",
    "Content-Type": "application/json"
    }

def upload_to_db(texts, embeddings, metadatas, pks):
    """
    Uploads the processed texts, embeddings, and metadata to a database.

    Args:
        texts (list): List of text chunks.
        embeddings (list): List of embeddings corresponding to the text chunks.
        metadatas (list): List of metadata dictionaries for each text chunk.
    """
    # Example URL for the database API endpoint
   
    for text, embedding, metadata, pk in zip(texts, embeddings, metadatas, pks):
        payload = {
            "collectionName": "policy_docs",
            "data": [{
                "text": text,
                "vector": embedding,
                "metadata": metadata,
                "primary_key": pk
            }]
        }

        url = os.getenv("API_URL") + "insert"
        response = requests.post(url, headers=headers, data=json.dumps(payload))

        print(response.json())
    if response.status_code == 200:
        print("Data uploaded successfully.")
    else:
        print(f"Failed to upload data: {response.status_code} - {response.text}")

def retrieve(query, top_k = 5):
    """
    Retrieves the top K chunks from the Milvus database based on a query.
    
    Args:
        query (str): The query string to search for.
        top_k (int): The number of top results to retrieve.
    
    Returns:
        list: A list of retrieved chunks.
    """
    payload = {
        "collectionName": "policy_docs",
        "data": [query],
        "limit": top_k,
        "outputFields": ["primary_key", "text", "metadata"],
        "searchParams": {
            "metric_type": "IP",
            "params": {
                "nprobe": 10
            }
        }
    }
    
    url = os.getenv("API_URL") + "search"
    response = requests.post(url, headers=headers, data=json.dumps(payload))

    print(response.json())

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Failed to retrieve chunks. Status code: {response.status_code}")
        return []