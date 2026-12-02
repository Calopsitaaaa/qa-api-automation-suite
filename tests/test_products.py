import requests
from jsonschema import validate

PRODUCT_SCHEMA = {
    "type": "object",
    "required": ["id", "title", "price", "category", "stock"],
    "properties": {
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "price": {"type": "number"},
        "category": {"type": "string"},
        "stock": {"type": "integer"},
    },
}


class TestProductsAPI:
    def test_get_all_products_success(self, base_url):
        response = requests.get(f"{base_url}/products")
        body = response.json()

        assert response.status_code == 200
        assert "products" in body
        assert len(body["products"]) > 0
        assert body["total"] >= len(body["products"])

    def test_get_single_product_contract(self, base_url):
        response = requests.get(f"{base_url}/products/1")
        body = response.json()

        assert response.status_code == 200
        validate(instance=body, schema=PRODUCT_SCHEMA)

    def test_get_nonexistent_product_returns_404(self, base_url):
        response = requests.get(f"{base_url}/products/999999")

        assert response.status_code == 404
        assert "message" in response.json()

    def test_search_products_with_valid_query(self, base_url):
        query = "phone"
        response = requests.get(f"{base_url}/products/search", params={"q": query})
        body = response.json()

        assert response.status_code == 200
        assert isinstance(body["products"], list)

    def test_pagination_limit_and_skip(self, base_url):
        response = requests.get(f"{base_url}/products", params={"limit": 5, "skip": 10})
        body = response.json()

        assert response.status_code == 200
        assert len(body["products"]) == 5
        assert body["skip"] == 10
        assert body["products"][0]["id"] == 11

    def test_create_product_payload(self, base_url, default_headers):
        payload = {
            "title": "Mechanical Keyboard RGB",
            "price": 299.90,
            "category": "electronics",
        }
        response = requests.post(
            f"{base_url}/products/add", json=payload, headers=default_headers
        )
        body = response.json()

        assert response.status_code == 201
        assert body["title"] == payload["title"]
        assert "id" in body
