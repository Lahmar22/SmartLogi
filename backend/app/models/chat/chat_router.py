from fastapi import APIRouter, HTTPException

from backend.app.models.chat.chat_schemas import ChatRequest, ChatResponse
from backend.app.models.chat.llm_service import generate_response

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("/completions", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        answer = await generate_response(request.message)

        return ChatResponse(response=answer)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="LLM service unavailable"
        )