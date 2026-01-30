# ai-log-insight

AI-powered log analysis playground built step by step with a DevOps and software engineering mindset.

The objective of this project is to ingest application logs, store them in a structured way, and progressively evolve toward AI-assisted log analysis, incident investigation, and root-cause insights.

The project is developed incrementally (Day 1, Day 2, Day 3, …), with each iteration introducing real architectural and functional improvements.

---

## Day 3 – Semantic Log Search with Embeddings

Day 3 introduces the first real AI capability into the platform: **semantic search over logs**.

Instead of filtering logs only by keywords or fixed fields, logs are now converted into vector embeddings and indexed in a vector database.  
This allows searching logs by *meaning*, not just by exact text matches.

---

## Architecture – Day 3

![ai-log-insight Day 3 Architecture](./ai-log-insight-day3-diagram.png)

### Components

- **Ingestion Service**
  - Python-based service
  - Sends structured JSON logs to the backend API
  - Simulates logs produced by multiple microservices

- **API Service**
  - Built with FastAPI
  - Responsibilities:
    - Persist logs into SQLite
    - Generate embeddings from log messages
    - Store embeddings in a FAISS vector index
    - Expose semantic search endpoints

- **Vector Store**
  - FAISS (in-process vector database)
  - Stores embeddings generated from log messages
  - Enables similarity search using cosine / L2 distance

- **Dashboard**
  - Minimal UI served via Nginx
  - Allows users to run semantic queries against logs
  - Displays the most relevant log entries

---

## What Changed from Day 2

Compared to Day 2:

- Added vector embeddings for log messages
- Introduced FAISS for similarity search
- Added a semantic search API endpoint
- Dashboard supports natural-language-style queries
- Search is no longer based on exact keywords only

---

## How Semantic Search Works

1. A log message is ingested via `POST /logs`
2. The log is stored in SQLite
3. The log message is converted into a vector embedding
4. The embedding is stored in a FAISS index
5. When a query is submitted:
   - The query text is embedded
   - FAISS retrieves the most similar log vectors
   - Matching logs are returned to the client

---

## API Endpoints (Day 3)

### Health Check

GET /health


---

### Log Ingestion



POST /logs


Example payload:

```json
{
  "timestamp": "2026-01-28T11:00:00Z",
  "level": "ERROR",
  "service": "payment",
  "message": "Payment timeout from gateway"
}


This endpoint:

Stores the log in SQLite

Generates and stores an embedding for the log message

Semantic Log Search
POST /logs/semantic-search


Example payload:

{
  "text": "payment timeout",
  "k": 5
}


Returns the k most semantically similar log entries.

Tech Stack (Day 3)

Python 3.11

FastAPI + Uvicorn

SQLite (log persistence)

FAISS (vector similarity search)

SentenceTransformers (log embeddings)

NumPy

Nginx (dashboard)

Docker

Docker Compose

Repository Structure
ai-log-insight/
│
├── api/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── ingestion-service/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── dashboard/
│   ├── index.html
│   └── Dockerfile
│
├── docker-compose.yml
├── ai-log-insight-day3-diagram.png
└── README.md

How to Run

Make sure Docker and Docker Compose are installed.

docker-compose up --build

Access the services

API health:

http://localhost:8000/health


Dashboard:

http://localhost:8080


From the dashboard, you can run semantic queries such as:

payment timeout

order processing failed

retry payment

Current Limitations (Day 3)

No LLM-based reasoning yet

No root-cause explanation

In-memory FAISS index (single node)

Minimal UI

No authentication or rate limiting

These limitations are intentional and will be addressed in the next iterations.

Next Steps

Planned roadmap:

Day 4

Retrieval-Augmented Generation (RAG)

Natural language explanations of incidents

Root-cause suggestions based on log context

Day 5+

Improved dashboard

Multi-service correlation

Security and observability improvements

Author

Abdalla Mady
Software Developer & DevOps Engineer