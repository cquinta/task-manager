"""Testes dos critérios de aceite definidos em docs/spec.md."""

import uuid


def test_health_returns_200(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


# RF-01 — Criar tarefa
def test_create_task_returns_201(client):
    r = client.post("/tasks", json={"title": "Estudar SDD"})
    assert r.status_code == 201
    body = r.json()
    assert body["title"] == "Estudar SDD"
    assert body["status"] == "todo"
    assert body["id"]
    assert body["created_at"]
    assert body["updated_at"]


def test_create_task_empty_title_returns_422(client):
    r = client.post("/tasks", json={"title": ""})
    assert r.status_code == 422


# RF-02 — Listar tarefas
def test_list_tasks_returns_list(client):
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B", "status": "done"})
    r = client.get("/tasks")
    assert r.status_code == 200
    assert len(r.json()) == 2


def test_list_tasks_filter_by_status(client):
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B", "status": "done"})
    r = client.get("/tasks", params={"status": "done"})
    assert r.status_code == 200
    assert len(r.json()) == 1
    assert r.json()[0]["title"] == "B"


# RF-03 — Buscar tarefa
def test_get_task_found(client):
    created = client.post("/tasks", json={"title": "X"}).json()
    r = client.get(f"/tasks/{created['id']}")
    assert r.status_code == 200
    assert r.json()["id"] == created["id"]


def test_get_task_not_found(client):
    r = client.get(f"/tasks/{uuid.uuid4()}")
    assert r.status_code == 404
    assert "detail" in r.json()


# RF-04 — Atualizar tarefa
def test_update_task(client):
    created = client.post("/tasks", json={"title": "X"}).json()
    r = client.put(f"/tasks/{created['id']}", json={"status": "done"})
    assert r.status_code == 200
    assert r.json()["status"] == "done"


def test_update_task_not_found(client):
    r = client.put(f"/tasks/{uuid.uuid4()}", json={"title": "Y"})
    assert r.status_code == 404


# RF-05 — Remover tarefa
def test_delete_task(client):
    created = client.post("/tasks", json={"title": "X"}).json()
    r = client.delete(f"/tasks/{created['id']}")
    assert r.status_code == 204


def test_delete_task_not_found(client):
    r = client.delete(f"/tasks/{uuid.uuid4()}")
    assert r.status_code == 404
