from pydantic import BaseModel


class AnalogyRequest(BaseModel):
    technical_issue: str
    mode: str