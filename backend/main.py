from fastapi import FastAPI
from pydantic import BaseModel

from backend.services.analogy_service import generate_analogy

app = FastAPI()


class AnalogyRequest(BaseModel):
    technical_issue: str


@app.get("/")
def root():
    return {"message": "Technical Analogy Creator API"}


@app.post("/analogy")
def create_analogy(request: AnalogyRequest):
    analogy = generate_analogy(request.technical_issue)

    return {
        "analogy": analogy
    }