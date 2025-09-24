FROM python:3.10-slim

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем файлы проекта внутрь контейнера
COPY . .

# Устанавливаем требуемые зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Экспонируем порт 8000 для внешнего доступа
EXPOSE 8000

# Команда для запуска приложения
CMD ["uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"]