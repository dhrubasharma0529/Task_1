import uuid
from database.mysql_db import get_mysql_connection

def save_document_metadata(document_id: str, filename: str, strategy: str, chunk_size: int, total_chunks: int):
    conn = get_mysql_connection()
    
    if not conn:
        return False

    try:
        print(f"the connections is established{conn}")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO documents (document_id, filename, strategy, chunk_size, total_chunks)
            VALUES (%s, %s, %s, %s, %s)
        """, (document_id, filename, strategy, chunk_size, total_chunks))
        conn.commit()
        return True
    finally:
        cursor.close()
        conn.close()


def save_chunk_metadata(document_id: str, chunk_index: int, chunk_text: str, pinecone_id: str):
    conn = get_mysql_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()
        chunk_id = uuid.uuid4().hex
        cursor.execute("""
            INSERT INTO chunks (document_id, chunk_id, chunk_index, chunk_text, pinecone_id)
            VALUES (%s, %s, %s, %s, %s)
        """, (document_id, chunk_id, chunk_index, chunk_text, pinecone_id))
        conn.commit()
        return True
    finally:
        cursor.close()
        conn.close()
