from fastapi import FastAPI,APIRouter, UploadFile, File, HTTPException, Query
import uuid
from services.text_pdf_extract import extract_text
from services.text_normalize import normalize_text
from services.clean_text_chunked import chunk_text_fixed, chunk_text_sentences
from services.upserting_text import upsert_chunks
from services.metadata import save_document_metadata, save_chunk_metadata

router = APIRouter()


@router.post("/")
async def upload_file(file: UploadFile = File(...),
                      strategy: str = Query("fixed", description="Chunking strategy: fixed or sentence"),
                      chunk_size: int = Query(500, description="Chunk size in characters or max sentences")):

    try:
        raw_text = extract_text(file)
        clean_text = normalize_text(raw_text)
        if strategy == "fixed":
            chunks = chunk_text_fixed(clean_text, chunk_size)
        elif strategy == "sentence":
            chunks = chunk_text_sentences(clean_text, chunk_size)
        else:
            raise ValueError("Invalid strategy. Choose 'fixed' or 'sentence'.")
        

        document_id = uuid.uuid4().hex

        # Embedded + upsert into Pinecone
        save_document_metadata(document_id, file.filename, strategy, chunk_size, len(chunks))

        # Embedded & upsert chunks, save chunk metadata
        for i, chunk in enumerate(chunks):
            pinecone_id = f"{document_id}_{i}"  # match your upsert_chunks id
            upsert_chunks([chunk], document_id)  # note: your function expects list of chunks
            save_chunk_metadata(document_id, i, chunk, pinecone_id)

        return {
            "filename": file.filename,
            "document_id": document_id,
            "num_chunks": len(chunks),
            "preview": chunks[:3] 
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        print("ERROR in /upload:", e)
        raise HTTPException(status_code=500, detail=str(e))