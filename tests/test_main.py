import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.tools.custom_tools import calculate_expression

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"

def test_custom_tool_execution():
    result = calculate_expression.invoke({"expression": "10 * 5 + 50"})
    assert "Calculation Result: 100" in result

def test_chat_endpoint_validation():
    # Test empty prompt error
    response = client.post("/api/v1/chat", json={"prompt": "   ", "thread_id": "test_env"})
    assert response.status_code == 422 or response.status_code == 400

def test_chat_endpoint_success():
    response = client.post("/api/v1/chat", json={"prompt": "Calculate 5 + 5", "thread_id": "test_env"})
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert "10" in response.json()["response"]