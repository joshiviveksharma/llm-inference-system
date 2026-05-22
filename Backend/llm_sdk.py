from datetime import datetime
import uuid
import time
import requests

from providers.openai_provider import generate as openai_generate
from providers.gemini_provider import generate as gemini_generate

INGESTION_URL = "http://backend:8000/ingest"


class LLMWrapper:

    def generate_response(
        self,
        session_id,
        messages,
        provider="openai"
    ):

        start_time = time.time()

        try:

            if provider == "openai":
                assistant_message = openai_generate(messages)

            elif provider == "gemini":
                assistant_message = gemini_generate(messages)

            else:
                assistant_message = "Unsupported provider"

            latency_ms = int((time.time() - start_time) * 1000)

            log = {
                "request_id": str(uuid.uuid4()),
                "session_id": session_id,
                "provider": provider,
                "model": "dynamic-provider",
                "latency_ms": latency_ms,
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
                "provider": provider,
                "status": "error",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }

            requests.post(
                INGESTION_URL,
                json=log
            )

            return "AI service temporarily unavailable"