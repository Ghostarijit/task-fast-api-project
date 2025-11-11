import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.src.core.database import Base, engine, SessionLocal

# ✅ Test DB setup (optional, for isolation)
Base.metadata.create_all(bind=engine)

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c
