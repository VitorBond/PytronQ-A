# api/questions.py

from fastapi import APIRouter, HTTPException
from typing import List

from sqlalchemy.exc import SQLAlchemyError

from models.question import Question as DBQuestion
from schemas.question import Question, QuestionCreate
from db.connection import SessionLocal

router = APIRouter()

@router.get("/questions", response_model=List[Question])
def read_questions():
    with SessionLocal() as session:
        return session.query(DBQuestion).all()

@router.post("/questions")
def create_question(question: QuestionCreate):
    new_question = DBQuestion(**question.dict())
    with SessionLocal() as session:
        session.add(new_question)
        session.commit()
        session.refresh(new_question)
        return new_question

@router.get("/questions/{id}", response_model=Question)
def read_question(id: int):
    with SessionLocal() as session:
        question = session.query(DBQuestion).filter_by(id=id).first()
        if not question:
            raise HTTPException(status_code=404, detail="Вопрос не найден")
        return question

@router.delete("/questions/{id}")
def delete_question(id: int):
    with SessionLocal() as session:
        question = session.query(DBQuestion).filter_by(id=id).first()
        if not question:
            raise HTTPException(status_code=404, detail="Вопрос не найден")
        session.delete(question)
        session.commit()