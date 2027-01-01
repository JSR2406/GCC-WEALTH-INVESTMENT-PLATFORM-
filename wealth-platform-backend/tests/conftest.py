"""No DB or providers: test the mounted read-only FastAPI sandbox."""
import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client
