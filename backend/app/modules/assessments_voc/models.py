from enum import Enum

from sqlalchemy import Column, Integer, String, Enum as SAEnum, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class RIASECType(str, Enum):
    Realistic = "Realistic"
    Investigative = "Investigative"
    Artistic = "Artistic"
    Social = "Social"
    Enterprising = "Enterprising"
    Conventional = "Conventional"


class VocationalQuestion(Base):
    __tablename__ = "vocational_questions"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String, nullable=False)
    riasec_type = Column(SAEnum(RIASECType), nullable=False)


class VocationalAnswer(Base):
    __tablename__ = "vocational_answers"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, index=True, nullable=False)
    question_id = Column(Integer, ForeignKey("vocational_questions.id"), nullable=False)
    answer_value = Column(Integer, nullable=False)

    question = relationship("VocationalQuestion")


class VocationalResult(Base):
    __tablename__ = "vocational_results"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, unique=True, index=True, nullable=False)

    realistic = Column(Integer, nullable=False, default=0)
    investigative = Column(Integer, nullable=False, default=0)
    artistic = Column(Integer, nullable=False, default=0)
    social = Column(Integer, nullable=False, default=0)
    enterprising = Column(Integer, nullable=False, default=0)
    conventional = Column(Integer, nullable=False, default=0)

    dominant_type = Column(SAEnum(RIASECType), nullable=False)
