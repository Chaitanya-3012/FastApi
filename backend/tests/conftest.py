import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient

load_dotenv(Path(__file__).resolve().parents[1] / ".env.test")

test_db_url = os.getenv("TEST_DB_URL")
if not test_db_url:
    raise RuntimeError("TEST_DB_URL is not set in backend/.env.test")

os.environ["db_url"] = test_db_url

from backend.db import engine
from backend.db_model import Base
from backend.main import app


@pytest.fixture(autouse=True)
def reset_database():
    database_name = engine.url.database or ""
    if not database_name.endswith("_test"):
        raise RuntimeError("Refusing to run tests against a non-test database")

    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client