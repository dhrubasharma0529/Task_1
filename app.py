from fastapi import FastAPI
from routes.upload import router as upload_router
from routes.rag_api import router as chat_router

app = FastAPI(title="RAG Document API")

# Include routers with optional prefixes
app.include_router(upload_router, prefix="/upload", tags=["Upload"])
app.include_router(chat_router, prefix="/chat", tags=["Chat"])