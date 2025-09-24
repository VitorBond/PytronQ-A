import os

import pytest
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from db.connection import Base
from models.question import Question


@pytest.fixture(scope='module')
def test_db_session():
    load_dotenv()
    DATABASE_URL = os.getenv("DATABASE_URL")
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    yield Session()

def test_create_question(test_db_session):
    question_data = {'text': 'Test question'}
    question = Question(**question_data)
    test_db_session.add(question)
    test_db_session.commit()
    assert len(test_db_session.query(Question).all()) == 1