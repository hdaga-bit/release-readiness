from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status":"healthy"}
    print(response.json())
    print(response)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"name": "release-readiness", "version": "0.1.0"}

def test_unknown_path():
    response = client.get("/unknown_path")
    assert response.status_code == 404
    assert response.json() == {"detail":"Not Found"}
    print(dir(response))