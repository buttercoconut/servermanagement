import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# Dummy token for admin
admin_token = "Bearer <admin_token>"


def test_create_server():
    response = client.post(
        "/servers/",
        json={
            "hostname": "srv1",
            "ip_address": "192.168.1.10",
            "os": "Ubuntu 22.04",
            "cpu_cores": 4,
            "memory_gb": 16,
            "disk_gb": 200,
        },
        headers={"Authorization": admin_token},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["hostname"] == "srv1"
