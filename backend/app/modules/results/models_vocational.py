from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class VocationalResult(Base):
    __tablename__ = "vocational_results"

    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("assessment_sessions.id"), unique=True)

    # Pontos por RIASEC
    r = Column(Float)
    i = Column(Float)
    a = Column(Float)
    s = Column(Float)
    e = Column(Float)
    c = Column(Float)

    session = relationship("AssessmentSession")
