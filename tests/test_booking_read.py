import requests


def test_get_all_bookings_returns_list(base_url):
    r = requests.get(f"{base_url}/booking", timeout=30)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) > 0
    assert "bookingid" in data[0]


def test_get_booking_by_id_has_expected_fields(base_url):
    """Schema check: a booking record should contain the core fields."""
    ids = requests.get(f"{base_url}/booking", timeout=30).json()
    booking_id = ids[0]["bookingid"]
    r = requests.get(
        f"{base_url}/booking/{booking_id}",
        headers={"Accept": "application/json"},
        timeout=30,
    )
    assert r.status_code == 200
    body = r.json()
    for field in ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"]:
        assert field in body, f"Missing field: {field}"


def test_get_nonexistent_booking_returns_404(base_url):
    """Negative case: an unknown booking id should return 404."""
    r = requests.get(
        f"{base_url}/booking/99999999",
        headers={"Accept": "application/json"},
        timeout=30,
    )
    assert r.status_code == 404
