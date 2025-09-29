import pytest
import os
import requests

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", "https://petstore.swagger.io/v2")

@pytest.fixture(scope="session")
def http_session():
    return requests
