from pydantic import BaseModel

class StartAssessment(BaseModel):
    type: str  # qi ou vocational

class AnswerQi(BaseModel):
    question_id: int
    answer: str

class FinishAssessment(BaseModel):
    session_id: int
