from contextlib import asynccontextmanager
from fastapi import FastAPI
from alembic.config import Config
from alembic.command import upgrade
from api import questions, answers  # Импортируем роуты

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Выполняемые действия при старте приложения
    print("Приложение запущено.")
    yield
    # Действия перед остановкой приложения
    print("Приложение остановлено.")

app = FastAPI(title="API Сервис Вопросов и Ответов",
              description="REST API для обработки вопросов и ответов.",
              version="1.0.0",
              lifespan=lifespan)


# Регистрация роутов
app.include_router(questions.router, tags=["Вопросы"])
app.include_router(answers.router, tags=["Ответы"])