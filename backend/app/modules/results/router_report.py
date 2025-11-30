from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.core.auth import get_current_user
from .models_report import Report

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/session/{session_id}")
def get_report(session_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    report = db.query(Report).filter(Report.session_id == session_id).first()
    return report
