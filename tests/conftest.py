import pytest

BASE_URL = "https://dummyjson.com"


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def default_headers():
    return {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
