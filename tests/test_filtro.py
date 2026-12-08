import pytest
from fastapi.testclient import TestClient

from app.main import app, reset_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def limpa_banco():
    reset_db()
    yield
    reset_db()


def test_sem_filtro_lista_todas():
    client.post("/tasks", json={"title": "A", "done": True})
    client.post("/tasks", json={"title": "B", "done": False})
    assert len(client.get("/tasks").json()) == 2


def test_filtra_concluidas():
    client.post("/tasks", json={"title": "A", "done": True})
    client.post("/tasks", json={"title": "B", "done": False})
    resposta = client.get("/tasks?done=true")
    assert resposta.status_code == 200
    assert [t["title"] for t in resposta.json()] == ["A"]
