from openai import OpenAI
from datetime import datetime
import uuid
import time
import requests
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

INGESTION_URL = "http://backend:8000/ingest"


class LLMWrapper:

    def generate_response(
        self,
        session_id,
        messages,
        model="gpt-3.5-turbo"
    ):

        start_time = time.time()

        try:

            response = client.chat.completions.create(
                model=model,
                messages=messages
            )

            latency_ms = int((time.time() - start_time) * 1000)

            assistant_message = response.choices[0].message.content

            log = {
                "request_id": str(uuid.uuid4()),
                "session_id": session_id,
                "provider": "openai",
                "model": model,
                "latency_ms": latency_ms,
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
                "status": "success",
                "timestamp": datetime.utcnow().isoformat(),
                "input_preview": messages[-1]["content"][:100],
                "output_preview": assistant_message[:100]
            }

            requests.post(
                INGESTION_URL,
                json=log
            )

            return assistant_message

        except Exception as e:

            log = {
                "request_id": str(uuid.uuid4()),
                "session_id": session_id,
                "provider": "openai",
                "model": model,
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }

            requests.post(
                INGESTION_URL,
                json=log
            )

            return "AI service temporarily unavailable"