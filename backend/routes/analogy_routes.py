from fastapi import APIRouter

from backend.models.schemas import AnalogyRequest
from backend.services.analogy_service import generate_analogy


router = APIRouter()


@router.post("/analogy")
def create_analogy(request: AnalogyRequest):
    analogy = generate_analogy(
        request.technical_issue,
        request.mode,
    )

    return {"analogy": analogy}
