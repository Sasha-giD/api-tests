import pytest
from config.settings import BASE_URL

def test_1072570_numberOfImages(api_client):
    response = api_client.get(f"{BASE_URL}/api/product/1072570?fields=briefPDPMedia")
    assert response.status_code == 200
    body = response.json()
    assert body["briefPDPMedia"]["numberOfImages"] == 5