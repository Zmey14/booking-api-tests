import requests


BASE_URL = "https://restful-booker.herokuapp.com"


def test_get_200_json_not_empty():
    response = requests.get(f"{BASE_URL}/booking")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    for booking in data:
        assert "bookingid" in booking


def test_get_booking_by_id_returns_booking_detail():
    list_response = requests.get(f"{BASE_URL}/booking")
    assert list_response.status_code == 200
    data = list_response.json()
    booking_id = data[0]["bookingid"] 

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
        "lastname": "Tester",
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