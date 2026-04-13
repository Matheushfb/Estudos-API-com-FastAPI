from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_hello_world_returns_message() -> None:
    response = client.get("/api/v1/hello-world")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}
