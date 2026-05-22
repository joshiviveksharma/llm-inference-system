from database import chat_storage, inference_logs, metadata_storage
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from llm_sdk import LLMWrapper
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

conversations = {}
logs = []

llm = LLMWrapper()


class ChatRequest(BaseModel):
    session_id: str
    message: str
    provider: str = "openai"


class LogRequest(BaseModel):
    request_id: str
    session_id: str
    provider: str
    model: str
    status: str
    timestamp: str
    latency_ms: int | None = None
    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    total_tokens: int | None = None
    input_preview: str | None = None
    output_preview: str | None = None
    error: str | None = None


@app.get("/")
def home():
    return {
        "status": "running"
    }


@app.post("/chat")
def chat(req: ChatRequest):

    try:

        if req.session_id not in conversations:
            conversations[req.session_id] = []

        conversations[req.session_id].append({
            "role": "user",
            "content": req.message
        })

        chat_storage.append({
            "session_id": req.session_id,
            "role": "user",
            "content": req.message
        })

        assistant_message = llm.generate_response(
            session_id=req.session_id,
            messages=conversations[req.session_id],
            provider=req.provider
        )

        conversations[req.session_id].append({
            "role": "assistant",
            "content": assistant_message
        })

        chat_storage.append({
            "session_id": req.session_id,
            "role": "assistant",
            "content": assistant_message
        })

        return {
            "response": assistant_message
        }

    except Exception as e:

        print("ERROR:", str(e))

        raise HTTPException(
            status_code=500,
            detail="AI service temporarily unavailable"
        )


@app.post("/ingest")
def ingest_logs(log: LogRequest):

    logs.append(log.dict())

    inference_logs.append(log.dict())

    extracted_metadata = {
        "request_id": log.request_id,
        "session_id": log.session_id,
        "provider": log.provider,
        "model": log.model,
        "status": log.status,
        "timestamp": log.timestamp,
        "latency_ms": log.latency_ms
    }

    metadata_storage.append(extracted_metadata)

    return {
        "status": "received"
    }


@app.get("/logs")
def get_logs():
    return logs


@app.get("/conversations")
def get_conversations():
    return conversations


@app.get("/metadata")
def get_metadata():
    return metadata_storage


@app.get("/chat-storage")
def get_chat_storage():
    return chat_storage