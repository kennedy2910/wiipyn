from sqlalchemy.orm import Session
from .models import AssessmentSession, AssessmentType, AssessmentStatus
from .models_qi import QIAnswer, QIQuestion
from app.core.database import SessionLocal

def qi_start(user_id: int):
    db = SessionLocal()
    session = AssessmentSession(
        user_id=user_id,
        type=AssessmentType.qi,
        status=AssessmentStatus.in_progress
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    return session

def qi_answer(session_id: int, question_id: int, answer: str):
    db = SessionLocal()
    ans = QIAnswer(session_id=session_id, question_id=question_id, answer=answer)
    db.add(ans)
    db.commit()
    return ans

def qi_finish(session_id: int):
    db = SessionLocal()
    session = db.query(AssessmentSession).filter(AssessmentSession.id == session_id).first()
    session.status = AssessmentStatus.completed
    db.commit()
    return session
