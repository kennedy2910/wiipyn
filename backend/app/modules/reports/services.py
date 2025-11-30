from typing import Any, Dict

from sqlalchemy.orm import Session

from app.modules.assessments_voc import service as voc_service
from .models import Report
from .schemas import ReportSchema


# Será monkeypatchado nos testes; aqui é só stub
def qi_get_results(db: Session, session_id: str):
    """Placeholder para futuro módulo de QI."""
    return None


def build_report(db: Session, session_id: str) -> ReportSchema:
    # isso vai levantar ValueError se não houver respostas vocacionais
    voc_result = voc_service.voc_finish(db, session_id)

    try:
        qi_result = qi_get_results(db, session_id)
        qi_scores = getattr(qi_result, "scores", None)
    except Exception:
        qi_scores = None

    content: Dict[str, Any] = {
        "vocational_result": {
            "riasec_scores": voc_result.riasec_scores,
            "dominant_type": voc_result.dominant_type,
        },
        "qi_result": qi_scores,
        "interpretation_text": f"O tipo vocacional dominante é {voc_result.dominant_type}.",
    }

    report = db.query(Report).filter(Report.session_id == session_id).first()
    if not report:
        report = Report(session_id=session_id, content=content)
        db.add(report)
    else:
        report.content = content

    db.commit()
    db.refresh(report)

    return ReportSchema(session_id=session_id, content=content)
