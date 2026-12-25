from fastapi import APIRouter, Depends, HTTPException
from app.api.dependencies import get_current_user
from app.models.utilisateur.model_utilisateur import Utilisateur

from app.models.chat.chat_schemas import ChatRequest, ChatResponse
from app.models.chat.llm_service import generate_response

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("/completions", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: Utilisateur = Depends(get_current_user),
):

    try:
        answer = await generate_response(request.message)

        return ChatResponse(response=answer)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="LLM service unavailable"
        )