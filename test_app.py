import io
import os

os.environ.setdefault("GROQ_API_KEY", "test-key")

import pytest
from fastapi.testclient import TestClient

import main
from cv_reader import read_cv

client = TestClient(main.app)


def test_read_text_cv():
    assert read_cv(io.BytesIO(b"Asha Verma"), "cv.txt") == "Asha Verma"


def test_empty_cv_is_rejected():
    with pytest.raises(ValueError):
        read_cv(io.BytesIO(b"  "), "cv.txt")


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_wrong_file_type_returns_400():
    response = client.post("/letter", files={"cv": ("cv.jpeg", b"x")}, data={"advert": "job"})
    assert response.status_code == 400


def test_letter(monkeypatch):
    monkeypatch.setattr(main, "create_letter", lambda cv_text, advert: f"{cv_text} | {advert}")
    response = client.post("/letter", files={"cv": ("cv.txt", b"Asha")}, data={"advert": "job"})
    assert response.json() == {"letter": "Asha | job"}