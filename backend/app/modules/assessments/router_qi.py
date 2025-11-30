from fastapi import APIRouter, Depends
from app.core.auth import get_current_user
from .schemas import AnswerQi
from .service_qi import qi_start, qi_answer, qi_finish

router = APIRouter()

@router.post("/start")
def start_qi(current_user = Depends(get_current_user)):
    session = qi_start(current_user.id)
    return {"session_id": session.id}

@router.post("/answer")
def answer_qi(data: AnswerQi, current_user = Depends(get_current_user)):
    return qi_answer(session_id=data.question_id, question_id=data.question_id, answer=data.answer)

@router.post("/finish")
def finish_qi(session_id: int, current_user = Depends(get_current_user)):
    return qi_finish(session_id)
