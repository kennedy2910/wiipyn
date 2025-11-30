from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class QIQuestion(Base):
    __tablename__ = "qi_questions"

    id = Column(Integer, primary_key=True)
    block = Column(String)  # logica, memoria, verbal, espacial, atencao
    question_text = Column(String)

class QIAnswer(Base):
    __tablename__ = "qi_answers"

    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("assessment_sessions.id"))
    question_id = Column(Integer, ForeignKey("qi_questions.id"))
    answer = Column(String)

    session = relationship("AssessmentSession")
    question = relationship("QIQuestion")
