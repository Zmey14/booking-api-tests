import requests

from config import BASE_URL

# def test_something(token):        # pytest видит параметр token → вызывает фикстуру token()
#     print(token)                  # здесь уже готовая строка токена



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


def test_create_and_check_post(booking_payload, cleanup_bookings):
    response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_payload,
        headers={"Accept": "application/json"}
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["bookingid"], int)
    assert data["booking"] == booking_payload
    booking_id = data["bookingid"]
    cleanup_bookings.append(booking_id)
    get_response = requests.get(f"{BASE_URL}/booking/{booking_id}")
    assert get_response.status_code == 200
    data_created = get_response.json()
    assert booking_payload == data_created



def test_delete_booking_removes_it(token, booking_id):   
    delete_response = requests.delete(f"{BASE_URL}/booking/{booking_id}", headers={
        "Cookie": f"token={token}"
    })
    assert delete_response.status_code == 201
    assert requests.get(f"{BASE_URL}/booking/{booking_id}").status_code == 404


def test_delete_booking_without_token(booking_id):
    delete_response = requests.delete(f"{BASE_URL}/booking/{booking_id}")
    assert delete_response.status_code == 403
    get_response = requests.get(f"{BASE_URL}/booking/{booking_id}")
    assert get_response.status_code == 200
