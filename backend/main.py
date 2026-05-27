from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class AnalogyRequest(BaseModel):
    technical_issue: str


@app.get("/")
def root():
    return {
        "message": "Technical Analogy Creator API"
    }


@app.post("/analogy")
def create_analogy(request: AnalogyRequest):

    return {
        "received_topic": request.technical_issue,
        "status": "POST route working"
    }