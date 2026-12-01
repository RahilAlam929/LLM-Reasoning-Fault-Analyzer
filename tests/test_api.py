from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json()["status"] == "ok"

def test_analyze_endpoint():
    response = client.post("/analyze", json={
        "code": "print(1)\n", "hypotheses": ["Executing step: print output"]
    })
    assert response.status_code == 200
    assert "reasoning_fault" in response.json()
