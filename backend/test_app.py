"""Tests for the backend API."""

import pytest

from app import MAX_NAME_LENGTH, app


@pytest.fixture
def client():
    return app.test_client()


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("query", "name"),
    [("?name=Ama", "Ama"), ("", "stranger"), ("?name=%20", "stranger")],
)
def test_hello(client, query, name):
    response = client.get(f"/api/hello{query}")
    assert response.status_code == 200
    assert response.get_json()["message"].startswith(f"Hello, {name}!")


def test_hello_rejects_a_name_that_is_too_long(client):
    name = "a" * (MAX_NAME_LENGTH + 1)
    response = client.get("/api/hello", query_string={"name": name})
    assert response.status_code == 400
    assert "error" in response.get_json()
