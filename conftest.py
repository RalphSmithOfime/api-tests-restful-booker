import time
import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"
TIMEOUT = 30


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session", autouse=True)
def warm_up():
    """The free host can cold-start. Wait until /ping responds before running tests."""
    for _ in range(5):
        try:
            if requests.get(f"{BASE_URL}/ping", timeout=TIMEOUT).status_code == 201:
                return
        except requests.RequestException:
            pass
        time.sleep(3)
    pytest.fail("API did not become ready (GET /ping never returned 201)")


@pytest.fixture(scope="session")
def auth_token(base_url):
    r = requests.post(
        f"{base_url}/auth",
        json={"username": "admin", "password": "password123"},
        timeout=TIMEOUT,
    )
    assert r.status_code == 200, r.text
    token = r.json().get("token")
    assert token, f"No token in response: {r.text}"
    return token


@pytest.fixture
def sample_booking():
    return {
        "firstname": "Ralph",
        "lastname": "Ofime",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-01-01", "checkout": "2026-01-05"},
        "additionalneeds": "Breakfast",
    }
