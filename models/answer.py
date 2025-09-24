# models/answer.py

from datetime import datetime
from sqlalchemy import Column, Integer, ForeignKey, String, DateTime, Sequence, func
from sqlalchemy.orm import relationship
from db.connection import Base

class Answer(Base):
    __tablename__ = "answers"

    id = Column(Integer, Sequence("answers_id_seq"), primary_key=True, index=True)
    question_id = Column(Integer, ForeignKey('questions.id'), nullable=False)
    user_id = Column(String, nullable=False)
    text = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    question = relationship("Question", back_populates="answers")