from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime
import time
import uuid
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

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

conversations = {}
logs = []

class ChatRequest(BaseModel):
    session_id: str
    message: str


@app.get("/")
def home():
    return {"status": "running"}


@app.post("/chat")
def chat(req: ChatRequest):

    start_time = time.time()

    try:

        if req.session_id not in conversations:
            conversations[req.session_id] = []


        conversations[req.session_id].append({
            "role": "user",
            "content": req.message
        })

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=conversations[req.session_id]
        )

        assistant_message = response.choices[0].message.content


        conversations[req.session_id].append({
            "role": "assistant",
            "content": assistant_message
        })

        latency_ms = int((time.time() - start_time) * 1000)

        log = {
            "request_id": str(uuid.uuid4()),
            "session_id": req.session_id,
            "provider": "openai",
            "model": "gpt-3.5-turbo",
            "latency_ms": latency_ms,
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens,
            "status": "success",
            "timestamp": datetime.utcnow().isoformat(),
            "input_preview": req.message[:100],
            "output_preview": assistant_message[:100]
        }

        logs.append(log)

        return {
            "response": assistant_message,
            "log": log
        }
    except Exception as e:
        print("ERROR:", str(e))

    raise HTTPException(
        status_code=500,
        detail="AI service temporarily unavailable"
    )

@app.get("/logs")
def get_logs():
    return logs