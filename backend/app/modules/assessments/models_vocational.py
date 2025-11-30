from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class VocationalQuestion(Base):
    __tablename__ = "vocational_questions"

    id = Column(Integer, primary_key=True)
    category = Column(String)  # ex: R, I, A, S, E, C (RIASEC)
    question_text = Column(String)


class VocationalAnswer(Base):
    __tablename__ = "vocational_answers"

    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("assessment_sessions.id"))
    question_id = Column(Integer, ForeignKey("vocational_questions.id"))
    answer_value = Column(Integer)  # Likert 1–5 etc.

    session = relationship("AssessmentSession")
    question = relationship("VocationalQuestion")

