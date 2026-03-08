from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_create_product():
    response = client.post("/products", json={
        "name": "Test Produit",
        "category": "Test",
        "quantity": 5,
        "price": 10.5
    })
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Produit"

def test_get_products():
    response = client.get("/products")
    assert response.status_code == 200
    assert isinstance(response.json(), list)