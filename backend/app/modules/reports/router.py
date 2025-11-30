from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from .models import Report
from .services import build_report

router = APIRouter(
    prefix="/reports",
    tags=["Reports"],
)


@router.get("/session/{session_id}")
def get_report(session_id: str, db: Session = Depends(get_db)):
    report = db.query(Report).filter(Report.session_id == session_id).first()
    if report:
        return {"session_id": report.session_id, "content": report.content}

    try:
        schema = build_report(db, session_id)
    except ValueError:
        # sem respostas vocacionais
        raise HTTPException(status_code=404, detail="No vocational answers for this session")

    return {"session_id": schema.session_id, "content": schema.content}
