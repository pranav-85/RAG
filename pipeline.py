from core.pdf_parser import pdf_to_documents
from core.chunking import chunk_documents
from core.embed import embed_documents
from core.database import upload_to_db

import hashlib

example_pdf_path = "data/BAJHLIP23020V012223.pdf"

def construct_chunk_metadata(original_metadata: dict, chunk_index: int, source: str) -> dict:
    """
    Construct metadata for an individual text chunk.

    Returns:
        dict: Metadata dictionary to associate with a chunk.
    """
    source = original_metadata.get("source", "unknown")
    page = original_metadata.get("page", -1)
    chunk_id = f"{source}_p{page}_c{chunk_index}"

    # You can also hash the chunk_id if you want a compact version
    primary_key = hashlib.md5(chunk_id.encode()).hexdigest()

    return {
        "source": source,
        "page": page,
        "chunk_index": chunk_index,
        "chunk_id": chunk_id,
        "primary_key": primary_key
    }



def main():
    documents = pdf_to_documents(example_pdf_path)
    chunks = chunk_documents(documents)
    
    texts = []
    metadatas = []

    for i, chunk in enumerate(chunks):
        # Get original metadata (e.g., page/source)
        original_meta = chunk.metadata
        chunk_text = chunk.page_content.strip()

        if not chunk_text:
            continue  # Skip empty chunks

        # Construct new metadata
        meta = construct_chunk_metadata(original_meta, i, example_pdf_path.split("/")[-1])

        # Add to lists
        texts.append(chunk_text)
        metadatas.append(meta)
    
    pks = [meta["primary_key"] for meta in metadatas]

    embeddings = embed_documents(chunks)

    upload_to_db(texts, embeddings, metadatas, pks)



if __name__ == "__main__":
    main()