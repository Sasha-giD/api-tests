import pytest
from config.settings import BASE_URL

def test_product_code_in_cart(api_client):
    response = api_client.post(f"{BASE_URL}/api/cart/add?qty=1&productCode=2331133")
    assert response.status_code == 200
    response = api_client.get(f"{BASE_URL}/api/v2/cart?calculateCart=false")
    assert response.status_code == 200
    body = response.json()
    assert body["entries"][0]["product"]["code"] == "2331133"