import pytest
import requests
from config.settings import BASE_URL, TIMEOUT

@pytest.fixture
def api_client():
    """HTTP-клиент с общими настройками для всех тестов."""
    session = requests.Session()
    session.base_url = BASE_URL
    session.timeout = TIMEOUT
    yield session
    session.close()