# schemas/answer.py

from datetime import datetime
from pydantic import BaseModel

class AnswerBase(BaseModel):
    text: str
    user_id: str

class AnswerCreate(AnswerBase):
    pass

class Answer(AnswerBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True