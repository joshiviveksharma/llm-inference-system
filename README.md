# Lightweight SDK / Wrapper for LLM Inference Logging

## Overview

This project implements a lightweight SDK/wrapper around LLM API calls using FastAPI, OpenAI API, Docker, and Next.js.

The system captures inference metadata in real time and sends structured logs to an ingestion endpoint for observability and monitoring.

---

# Features

* Lightweight SDK wrapper around LLM calls
* Multi-turn chatbot support
* Real-time inference logging
* Structured metadata tracking
* Error handling and observability
* Dockerized deployment
* REST API endpoints
* Frontend chat interface

---

# Captured Metadata

The SDK captures:

* Request ID
* Session ID
* Provider name
* Model name
* Latency
* Prompt tokens
* Completion tokens
* Total tokens
* Request status
* Error messages
* Timestamps
* Input previews
* Output previews

---

# Tech Stack

## Backend

* FastAPI
* Python
* OpenAI SDK

## Frontend

* Next.js
* React

## DevOps

* Docker
* Docker Compose

---

# Project Structure

```text
llm-inference-system/
│
├── Backend/
│   ├── main.py
│   ├── llm_sdk.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── Frontend/
│   ├── pages/
│   │   └── index.js
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml
└── .gitignore
```

---

# API Endpoints

## Chat Endpoint

```http
POST /chat
```

Handles chatbot conversations and inference requests.

---

## Logs Endpoint

```http
GET /logs
```

Returns structured inference logs captured by the SDK.

---

# Running the Project

## Start Docker Containers

```bash
docker compose up --build
```

---

# Frontend

```text
http://localhost:3000
```

# Backend

```text
http://localhost:8000
```

---

# Example Logged Metadata

```json
{
  "request_id": "uuid",
  "session_id": "demo-session",
  "provider": "openai",
  "model": "gpt-4.1-mini",
  "latency_ms": 1200,
  "prompt_tokens": 15,
  "completion_tokens": 25,
  "total_tokens": 40,
  "status": "success",
  "timestamp": "2026-05-22T09:00:00Z"
}
```

---

# Error Handling

The system gracefully handles:

* invalid API keys
* quota exhaustion
* network/API failures
* runtime exceptions

Errors are captured and logged through the SDK wrapper.

---

# Future Improvements

* Database log storage
* Authentication
* Streaming responses
* Grafana dashboards
* Kafka ingestion pipeline
* Redis caching

---

# Author

Vivek Sharma

## Demo Screenshots

### Chatbot UI
![Chatbot](screenshots/chatbot.jpeg)

### Logs API
![Logs](screenshots/logs.png)

### Metadata API
![Metadata](screenshots/metadata.png)

### Chat Storage API
![Storage](screenshots/chat-storage.png)

### Docker Running
![Docker](screenshots/Docker-running.png)