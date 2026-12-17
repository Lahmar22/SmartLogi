import httpx
from app.core.config import settings


async def generate_response(message: str) -> str:

    url = f"{settings.VLLM_BASE_URL}/chat/completions"

    payload = {
        "model": settings.VLLM_MODEL,
        "messages": [
            {
                "role": "system",
                "content": "You are Assistia AI, a customer service assistant."
            },
            {
                "role": "user",
                "content": message
            }
        ],
        "temperature": 0.7,
        "max_tokens": 512
    }

    async with httpx.AsyncClient(timeout=120.0) as client:

        response = await client.post(
            url,
            json=payload
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]