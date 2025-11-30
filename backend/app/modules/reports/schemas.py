from typing import Any, Dict

from pydantic import BaseModel


class ReportSchema(BaseModel):
    session_id: str
    content: Dict[str, Any]

    class Config:
        from_attributes = True
