from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from . import service
from .schemas import (
    VocationalStartSchema,
    VocationalAnswerSchema,
    VocationalFinishSchema,
)

router = APIRouter(
    prefix="/assessments/voc",
    tags=["Vocational"],
)


@router.post("/start", status_code=status.HTTP_201_CREATED)
def start_voc(
    data: VocationalStartSchema | None = None,
    db: Session = Depends(get_db),
):
    session_id = service.voc_start(db, data.session_id if data else None)
    return {"session_id": session_id}


@router.post("/answer", status_code=status.HTTP_201_CREATED)
def answer_voc(data: VocationalAnswerSchema, db: Session = Depends(get_db)):
    try:
        service.voc_answer(db, data)
    except ValueError:
        raise HTTPException(status_code=400, detail="Unknown question_id")
    return {"message": "Answer saved."}


@router.post("/finish")
def finish_voc(data: VocationalFinishSchema, db: Session = Depends(get_db)):
    try:
        result = service.voc_finish(db, data.session_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="No answers for this session")

    return {
        "session_id": result.session_id,
        "riasec_scores": result.riasec_scores,
        "dominant_type": result.dominant_type,
    }
