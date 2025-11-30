from sqlalchemy import Column, Integer, ForeignKey, String, Enum, DateTime
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum
from datetime import datetime

class AssessmentType(str, enum.Enum):
    qi = "qi"
    vocational = "vocational"

class AssessmentStatus(str, enum.Enum):
    in_progress = "in_progress"
    completed = "completed"

class AssessmentSession(Base):
    __tablename__ = "assessment_sessions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    type = Column(Enum(AssessmentType))
    status = Column(Enum(AssessmentStatus), default=AssessmentStatus.in_progress)

    started_at = Column(DateTime, default=datetime.utcnow)
    finished_at = Column(DateTime)

    user = relationship("User")
