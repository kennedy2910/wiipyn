from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class QIResult(Base):
    __tablename__ = "qi_results"

    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("assessment_sessions.id"), unique=True)

    # Pontuações por bloco
    logic_score = Column(Float)
    memory_score = Column(Float)
    attention_score = Column(Float)
    verbal_score = Column(Float)
    spatial_score = Column(Float)

    # IQ Global
    iq_global = Column(Float)

    session = relationship("AssessmentSession")
