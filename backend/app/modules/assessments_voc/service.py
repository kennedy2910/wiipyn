import uuid
from typing import Dict

from sqlalchemy.orm import Session

from . import models
from .schemas import VocationalAnswerSchema, VocationalResultSchema


# ordem de prioridade em empate (importante pros testes)
RIASEC_PRIORITY = [
    models.RIASECType.Realistic,
    models.RIASECType.Investigative,
    models.RIASECType.Artistic,
    models.RIASECType.Social,
    models.RIASECType.Enterprising,
    models.RIASECType.Conventional,
]


def voc_start(db: Session, session_id: str | None = None) -> str:
    """Se não vier session_id, gera um UUID e apenas devolve."""
    if not session_id:
        session_id = str(uuid.uuid4())
    return session_id


def voc_answer(db: Session, data: VocationalAnswerSchema) -> models.VocationalAnswer:
    question = (
        db.query(models.VocationalQuestion)
        .filter(models.VocationalQuestion.id == data.question_id)
        .first()
    )
    if not question:
        raise ValueError("Question not found")

    answer = models.VocationalAnswer(
        session_id=data.session_id,
        question_id=data.question_id,
        answer_value=data.answer_value,
    )
    db.add(answer)
    db.commit()
    db.refresh(answer)
    return answer


def _calculate_riasec_scores(db: Session, session_id: str) -> Dict[str, int]:
    answers = (
        db.query(models.VocationalAnswer)
        .filter(models.VocationalAnswer.session_id == session_id)
        .all()
    )
    if not answers:
        raise ValueError("No answers for this session")

    scores: Dict[str, int] = {t.value: 0 for t in models.RIASECType}

    for ans in answers:
        t = ans.question.riasec_type.value
        scores[t] += ans.answer_value

    return scores


def voc_finish(db: Session, session_id: str) -> VocationalResultSchema:
    scores = _calculate_riasec_scores(db, session_id)

    # descobrir dominante com desempate pela prioridade
    dominant = None
    max_score = -1
    for t in RIASEC_PRIORITY:
        val = scores[t.value]
        if val > max_score:
            max_score = val
            dominant = t

    result = (
        db.query(models.VocationalResult)
        .filter(models.VocationalResult.session_id == session_id)
        .first()
    )
    if not result:
        result = models.VocationalResult(session_id=session_id, dominant_type=dominant)
        db.add(result)

    result.realistic = scores[models.RIASECType.Realistic.value]
    result.investigative = scores[models.RIASECType.Investigative.value]
    result.artistic = scores[models.RIASECType.Artistic.value]
    result.social = scores[models.RIASECType.Social.value]
    result.enterprising = scores[models.RIASECType.Enterprising.value]
    result.conventional = scores[models.RIASECType.Conventional.value]
    result.dominant_type = dominant

    db.commit()
    db.refresh(result)

    return VocationalResultSchema(
        session_id=session_id,
        riasec_scores=scores,
        dominant_type=result.dominant_type.value,
    )
