from sqlalchemy import Column, Integer, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base

class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("assessment_sessions.id"), unique=True)

    # JSON consolidado (QI + Vocacional + interpretações)
    content = Column(JSON)

    session = relationship("AssessmentSession")
