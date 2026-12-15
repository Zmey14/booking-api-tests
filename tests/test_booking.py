import requests
import pytest


BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture
def token():
    response = requests.post(
        f"{BASE_URL}/auth",
        json={"username": "admin", "password": "password123"},
    )
    assert response.status_code == 200
    assert "token" in response.json()
    return response.json()["token"]


def test_something(token):        # pytest видит параметр token → вызывает фикстуру token()
    print(token)                  # здесь уже готовая строка токена


@pytest.fixture
def booking_id(token):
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
    response = requests.post(
        f"{BASE_URL}/booking", json=payload, headers={"Accept": "application/json"}
    )
    assert response.status_code == 200
    created_id = response.json()["bookingid"]
    print("создаю бронь")
    yield created_id
    print("удаляю бронь")
    requests.delete(f"{BASE_URL}/booking/{created_id}",
                    headers={"Cookie": f"{token}"})


def test_get_200_json_not_empty():
    response = requests.get(f"{BASE_URL}/booking")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    for booking in data:
        assert "bookingid" in booking


def test_get_booking_by_id_returns_booking_detail(booking_id):
    response = requests.get(f"{BASE_URL}/booking/{booking_id}")
    assert response.status_code == 200
    booking = response.json()
    assert isinstance(booking["firstname"], str)
    assert isinstance(booking["lastname"], str)
    assert isinstance(booking["totalprice"], int)
    assert "checkin" in booking["bookingdates"]
    assert "checkout" in booking["bookingdates"]


def test_create_and_check_post():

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
    response = requests.post(
        f"{BASE_URL}/booking",
        json=payload,
        headers={"Accept": "application/json"}
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["bookingid"], int)
    assert data["booking"] == payload
    booking_id = data["bookingid"]
    get_response = requests.get(f"{BASE_URL}/booking/{booking_id}")
    assert get_response.status_code == 200
    data_created = get_response.json()
    assert payload == data_created


def test_delete_booking_removes_it(token, booking_id):   
    delete_response = requests.delete(f"{BASE_URL}/booking/{booking_id}", headers={
        "Cookie": f"token={token}"
    })
    assert delete_response.status_code == 201
    assert requests.get(f"{BASE_URL}/booking/{booking_id}").status_code == 404