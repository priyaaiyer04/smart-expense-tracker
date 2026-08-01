from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200

def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 10,
            "category": "Food",
            "date": "2026-08-01"
        },
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Coffee"

def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200

def test_filter_expenses():
    response = client.get("/expenses?category=Food")
    assert response.status_code == 200

def test_total():
    response = client.get("/expenses/total")
    assert response.status_code == 200

def test_delete():
    response = client.delete("/expenses/1")
    assert response.status_code in [200, 404]