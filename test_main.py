from fastapi.testclient import TestClient

from demo_api.main import app, students

client = TestClient(app)


def setup_function():
    students.clear()


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_get_student():
    created = client.post(
        "/students",
        json={"name": "Asha", "email": "asha@example.com"},
    )
    assert created.status_code == 201
    student_id = created.json()["id"]

    fetched = client.get(f"/students/{student_id}")
    assert fetched.status_code == 200
    assert fetched.json()["name"] == "Asha"


def test_update_student():
    created = client.post(
        "/students",
        json={"name": "Asha", "email": "asha@example.com"},
    )
    student_id = created.json()["id"]

    updated = client.put(
        f"/students/{student_id}",
        json={"name": "Asha Rao", "email": "asha.rao@example.com"},
    )
    assert updated.status_code == 200
    assert updated.json()["name"] == "Asha Rao"


def test_delete_student():
    created = client.post(
        "/students",
        json={"name": "Asha", "email": "asha@example.com"},
    )
    student_id = created.json()["id"]

    deleted = client.delete(f"/students/{student_id}")
    assert deleted.status_code == 204
    assert client.get(f"/students/{student_id}").status_code == 404


def test_missing_student_returns_404():
    response = client.get("/students/999")
    assert response.status_code == 404
