import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_server():
    response = client.post("/servers/", json={
        "hostname": "srv1",
        "ip_address": "192.168.1.10",
        "os": "linux",
        "cpu_cores": 4,
        "memory_gb": 16,
        "disk_gb": 200,
        "status": "active"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["hostname"] == "srv1"
