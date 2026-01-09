from services.clean_text_embedding import embedded_text
from database.pinecone_db import get_index

def upsert_chunks(chunks: list[str], document_id: str):
    index = get_index()
    vectors = []

    for i, chunk in enumerate(chunks):
        vectors.append({
            "id": f"{document_id}_{i}",
            "values": embedded_text(chunk),
            "metadata": {
                "document_id": document_id,
                "chunk_index": i,
                "text": chunk
            }
        })

    index.upsert(vectors)