# schemas/question.py

from datetime import datetime
from pydantic import BaseModel, validator, field_validator


class QuestionBase(BaseModel):
    text: str

class QuestionCreate(QuestionBase):
    pass

class Question(QuestionBase):
    id: int
    created_at: datetime

class Config:
        from_attributes = True