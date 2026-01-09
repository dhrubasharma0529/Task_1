# AI-Powered RAG Chat & Booking System

This project is a Retrieval-Augmented Generation (RAG) system built with FastAPI, Redis, MySQL, and document ingestion. It allows you to upload documents, generate embeddings, query a knowledge base, and manage interview bookings, all through a REST API.
---

## Features

- **Document Upload & Extraction**: Upload .pdf or .txt files and extract text using advanced parsing techniques.
- **Chunking Strategies**: Apply two different chunking strategies for optimal embedding generation.
- **Embedding Generation**: Generate embeddings and store them in a vector database (Pinecone, Qdrant, Weaviate, or Milvus).
- **Metadata Management**: Save and manage metadata in MySQL for efficient querying.
- **RAG Chat API**: Custom RAG chat API with multi-turn session handling using Redis for persistent conversations.
- **Interview Booking System**: Manage interview bookings with session storage in Redis.
- **FastAPI Endpoints**: Comprehensive REST API endpoints for all functionalities.

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/dhrubasharma0529/Task_1.git
   cd PALM_MIND_TASK
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   - Copy `.env.example` to `.env` and fill in your API keys, database URLs, etc.
   - Ensure Redis and MySQL are running and configured.

## Usage

1. **Start the server**:
   ```bash
   uvicorn app:app --reload
   ```

2. **Access the API documentation**:
   - Open your browser and go to `http://localhost:8000/docs` for interactive Swagger UI.

3. **Example API Usage**:
   - Upload a document: `POST /upload`
   - Query the knowledge base: `POST /rag/chat`
   - Book an interview: `POST /booking`

## API Endpoints

### Document Upload
- `POST /upload`: Upload .pdf or .txt files for processing.

### RAG Chat
- `POST /rag/chat`: Query the knowledge base with RAG.
- `GET /rag/history/{session_id}`: Retrieve chat history for a session.

### Interview Booking
- `POST /booking`: Create a new interview booking.
- `GET /booking/{id}`: Get booking details.
- `PUT /booking/{id}`: Update a booking.
- `DELETE /booking/{id}`: Cancel a booking.

For detailed API specifications, refer to the FastAPI documentation at `/docs`.

## Project Structure

```
PALM_MIND_TASK/
├── database/                # Database connection and configuration files
│   ├── __init__.py
│   ├── mysql_db.py          # MySQL database logic
│   ├── pinecone_db.py       # Pinecone vector database logic
│   └── redis_db.py          # Redis caching logic
├── routes/                  # API route definitions
│   ├── rag_api.py           # RAG-related endpoints
│   └── upload.py            # File upload endpoints
├── services/                # Core business logic and processing
│   ├── __init__.py
│   ├── booking_interview.py   # Interview booking logic
│   ├── clean_text_chunked.py  # Text chunking utilities
│   ├── clean_text_embedding.py# Embedding generation logic
│   ├── memory_chat.py         # Chat history and memory management
│   ├── metadata.py            # Metadata extraction/handling
│   ├── rag_and_booking.py     # Combined RAG and booking workflow
│   ├── text_normalize.py      # Text preprocessing and normalization
│   ├── text_pdf_extract.py    # PDF text extraction service
│   └── upserting_text.py      # Logic for inserting/updating text in DBs
├── .env                     # Environment variables (API keys, DB URLs)
├── .gitignore               # Files and folders to be ignored by Git
├── app.py                   # Main entry point of the application
└── requirements.txt         # Project dependencies

```

