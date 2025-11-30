from sqlalchemy import Column, Integer, String, JSON

from app.core.database import Base


class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, unique=True, index=True, nullable=False)
    content = Column(JSON, nullable=False)
