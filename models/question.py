# models/question.py

from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Sequence, func
from sqlalchemy.orm import relationship
from db.connection import Base

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, Sequence("questions_id_seq"), primary_key=True, index=True)
    text = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    answers = relationship("Answer", cascade="all,delete", back_populates="question")