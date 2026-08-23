import requests


def test_create_read_update_delete_booking(base_url, auth_token, sample_booking):
    """Full lifecycle: create a booking, read it, update it (auth), delete it (auth)."""
    # CREATE
    r = requests.post(
        f"{base_url}/booking",
        json=sample_booking,
        headers={"Accept": "application/json"},
        timeout=30,
    )
    assert r.status_code == 200, r.text
    created = r.json()
    booking_id = created["bookingid"]
    assert created["booking"]["firstname"] == sample_booking["firstname"]

    # READ
    r = requests.get(
        f"{base_url}/booking/{booking_id}",
        headers={"Accept": "application/json"},
        timeout=30,
    )
    assert r.status_code == 200
    assert r.json()["lastname"] == sample_booking["lastname"]

    # UPDATE (requires authentication)
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Cookie": f"token={auth_token}",
    }
    updated = dict(sample_booking, firstname="Ralphael", totalprice=200)
    r = requests.put(
        f"{base_url}/booking/{booking_id}", json=updated, headers=headers, timeout=30
    )
    assert r.status_code == 200, r.text
    assert r.json()["firstname"] == "Ralphael"
    assert r.json()["totalprice"] == 200

    # DELETE (requires authentication)
    r = requests.delete(
        f"{base_url}/booking/{booking_id}",
        headers={"Cookie": f"token={auth_token}"},
        timeout=30,
    )
    assert r.status_code == 201, r.text

    # CONFIRM DELETION
    r = requests.get(
        f"{base_url}/booking/{booking_id}",
        headers={"Accept": "application/json"},
        timeout=30,
    )
    assert r.status_code == 404
