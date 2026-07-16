# Enterprise Advanced RAG Assistant
Features: Incremental indexing, Hybrid Search, MultiQuery, MMR, Parent Retrieval, Re-ranking, Citations, Evaluation.

## Overview

Enterprise Advanced RAG Assistant is an AI-powered chatbot built using Streamlit, LangChain, OpenAI GPT-4o, and ChromaDB. It enables users to interact with enterprise documents using natural language and receive accurate, source-grounded responses with document citations.

The solution supports dynamic document ingestion, metadata tracking, duplicate detection, incremental indexing, semantic retrieval, and explainable AI responses.

---

## Features

- Upload PDF, DOCX, and TXT documents
- Automatic document ingestion and indexing
- Duplicate document detection using SHA256 hashing
- Incremental vector database updates
- Recursive chunking strategy
- OpenAI text-embedding-3-large embeddings
- ChromaDB vector store
- Semantic similarity search with MMR retrieval
- Source document and page citations
- Conversation history support
- Hallucination reduction through grounded prompting
- Streamlit-based user interface

---

## Architecture

```text
User
 │
 ▼
Streamlit UI
 │
 ▼
Document Processing
 │
 ├── PDF Loader
 ├── DOCX Loader
 ├── TXT Loader
 └── Metadata Extraction
 │
 ▼
Chunking
 │
 ▼
OpenAI Embeddings
 │
 ▼
ChromaDB Vector Store
 │
 ▼
Retriever (MMR Search)
 │
 ▼
GPT-4o
 │
 ▼
Answer + Citations
```

## Technology Stack

- Python
- Streamlit
- LangChain
- OpenAI GPT-4o
- OpenAI Embeddings
- ChromaDB
- PyPDF
- Docx2txt
- Unstructured

---

## Project Structure

```text
enterprise_rag_template/

├── app.py
├── chatbot.py
├── ingestion.py
├── retriever.py
├── metadata_manager.py
├── evaluation.py

├── docs/
├── db/chroma_db/
├── metadata/

├── requirements.txt
├── README.md
└── .env
```

---

## Installation

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

Linux/Mac:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## Run Application

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

---

## Supported File Types

- PDF
- DOCX
- TXT

---

## Sample Questions

```text
What are the benefits covered under this policy?
```

```text
What is the waiting period?
```

```text
Explain the claim approval process.
```

```text
What are the exclusions under this plan?
```

---

## Metadata Captured

Each chunk stores:

- Document Name
- Chunk ID
- Upload Time
- File Type
- Source Information

---

## Hallucination Reduction

- Grounded prompting
- Context-restricted answering
- Source-based validation
- No-answer fallback response

---

**Pls find the recorded video here for the project**
https://drive.google.com/file/d/1HlvHR-t7EclChsiEiKVvCkV7JLAH7X99/view?usp=drive_link

## Implemented By

MD Alam, Gupta, Shivani, SINGADI, RASHMI, Prasad, Shreya

Enterprise Advanced Retrieval-Augmented Generation (RAG) Assistant using Streamlit, LangChain, OpenAI GPT-4o, and ChromaDB.
