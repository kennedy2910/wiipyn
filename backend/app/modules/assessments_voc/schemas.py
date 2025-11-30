from typing import Dict, Optional

from pydantic import BaseModel


class VocationalStartSchema(BaseModel):
    session_id: Optional[str] = None


class VocationalAnswerSchema(BaseModel):
    session_id: str
    question_id: int
    answer_value: int


class VocationalFinishSchema(BaseModel):
    session_id: str


class VocationalResultSchema(BaseModel):
    session_id: str
    riasec_scores: Dict[str, int]
    dominant_type: str

    class Config:
        from_attributes = True  # pydantic v2
