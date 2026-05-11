from fastapi.testclient import TestClient

from hiring_agent.api.main import app


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_pipeline_endpoint_runs():
    payload = {
        "job": {
            "job_id": "api-job",
            "title": "AI Engineer",
            "company": "Acme",
            "text": "Need Python FastAPI RAG MCP Docker pytest guardrails observability",
        },
        "profile_chunks": [
            {"section": "skills", "text": "Python FastAPI RAG MCP Docker pytest observability"},
            {"section": "projects", "text": "Built guardrailed AI APIs and RAG systems."},
        ],
    }
    with TestClient(app) as client:
        response = client.post("/pipeline/run", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["score"]["score"] >= 80
    assert body["human_review_required"] is False

