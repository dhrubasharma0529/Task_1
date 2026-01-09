from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from services.rag_and_booking import run_agent  

router = APIRouter()


class QueryRequest(BaseModel):
    query: str
    session_id: Optional[str] = "api-session"
    name: Optional[str] = None
    email: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None

# -------------------- Endpoint -------------------- #
@router.post("/")
async def chat_endpoint(request: QueryRequest):
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty.")

    try:
        # Call the unified agent which handles both booking and RAG
        answer = run_agent(request.query, session_id=request.session_id)
        return {"answer": answer}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")
