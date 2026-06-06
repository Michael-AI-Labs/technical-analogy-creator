from fastapi import APIRouter, HTTPException

from backend.models.schemas import AnalogyRequest
from backend.services.analogy_service import generate_analogy
from backend.services.openai_service import OpenAIServiceError


router = APIRouter()


@router.post("/analogy")
def create_analogy(request: AnalogyRequest):
    try:
        analogy = generate_analogy(
            request.technical_issue,
            request.mode,
        )
    except OpenAIServiceError as exc:
        raise HTTPException(
            status_code=502,
            detail="Analogy generation failed",
        ) from exc

    return {"analogy": analogy}
