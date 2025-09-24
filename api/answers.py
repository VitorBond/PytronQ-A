# api/answers.py

from fastapi import APIRouter, HTTPException
from models.answer import Answer as DBAnswer
from models.question import Question as DBQuestion
from schemas.answer import Answer, AnswerCreate
from db.connection import SessionLocal

router = APIRouter()

@router.post("/questions/{question_id}/answers/")
def create_answer(question_id: int, answer: AnswerCreate):
    with SessionLocal() as session:
        question = session.query(DBQuestion).filter_by(id=question_id).first()
        if not question:
            raise HTTPException(status_code=404, detail="Вопрос не найден")
        new_answer = DBAnswer(question_id=question_id, **answer.dict())
        session.add(new_answer)
        session.commit()
        session.refresh(new_answer)
        return new_answer

@router.get("/answers/{id}", response_model=Answer)
def read_answer(id: int):
    with SessionLocal() as session:
        answer = session.query(DBAnswer).filter_by(id=id).first()
        if not answer:
            raise HTTPException(status_code=404, detail="Ответ не найден")
        return answer

@router.delete("/answers/{id}")
def delete_answer(id: int):
    with SessionLocal() as session:
        answer = session.query(DBAnswer).filter_by(id=id).first()
        if not answer:
            raise HTTPException(status_code=404, detail="Ответ не найден")
        session.delete(answer)
        session.commit()