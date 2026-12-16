
import pytest

from app import app, products


@pytest.fixture
def client():
    app.config["TESTING"] = True

    # Reset database before every test
    products.clear()
    products.extend([
        {"id": 1, "name": "Laptop", "price": 50000},
        {"id": 2, "name": "Smartphone", "price": 20000},
        {"id": 3, "name": "Headphones", "price": 2000}
    ])

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["message"] == "Product API is running"


def test_get_products(client):
    response = client.get("/products")
    assert response.status_code == 200
    assert len(response.json) == 3


def test_get_single_product(client):
    response = client.get("/products/1")
    assert response.status_code == 200
    assert response.json["name"] == "Laptop"


def test_product_not_found(client):
    response = client.get("/products/99")
    assert response.status_code == 404


def test_add_product(client):
    response = client.post(
        "/products",
        json={"name": "Keyboard", "price": 1500}
    )

    assert response.status_code == 201
    assert response.json["name"] == "Keyboard"
    assert response.json["price"] == 1500


def test_add_product_without_data(client):
    response = client.post("/products", json={})
    assert response.status_code == 400


def test_add_product_with_invalid_name(client):
    response = client.post(
        "/products",
        json={"name": "   ", "price": 1000}
    )
    assert response.status_code == 400


def test_add_product_with_invalid_price(client):
    response = client.post(
        "/products",
        json={"name": "Mouse", "price": -100}
    )
    assert response.status_code == 400

