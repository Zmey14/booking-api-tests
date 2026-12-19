import pytest
import requests

from config import BASE_URL


@pytest.fixture(scope="session")
def token():
    response = requests.post(
        f"{BASE_URL}/auth",
        json={"username": "admin", "password": "password123"},
    )
    assert response.status_code == 200
    assert "token" in response.json()
    return response.json()["token"]


@pytest.fixture
def booking_payload():
    payload = {
            "firstname": "Mikhail",
            "lastname": "Shumaher",
            "totalprice": 150,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-20",
                "checkout": "2026-12-25"
            },
            "additionalneeds": "Breakfast"
        }
    return payload
    

@pytest.fixture
def booking_id(token, booking_payload):
    response = requests.post(
        f"{BASE_URL}/booking", json=booking_payload, headers={"Accept": "application/json"}
    )
    assert response.status_code == 200
    created_id = response.json()["bookingid"]
    print("создаю бронь")
    yield created_id
    print("удаляю бронь")
    requests.delete(f"{BASE_URL}/booking/{created_id}",
                    headers={"Cookie": f"token={token}"})


@pytest.fixture
def cleanup_bookings(token):
    ids = []
    yield ids                                   # тест получает этот список
    for booking_id in ids:                      # после теста: удаляем всё, что тест туда положил
        requests.delete(
            f"{BASE_URL}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
        )