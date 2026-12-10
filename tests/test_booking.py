import requests


def test_get_200_json_not_empty():
    url = "https://restful-booker.herokuapp.com/booking"
    response = requests.get(url)
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    for booking in data:
        assert "bookingid" in booking


def test_get_booking_by_id_returns_booking_detail():
    list_response = requests.get("https://restful-booker.herokuapp.com/booking")
    assert list_response.status_code == 200
    data = list_response.json()
    booking_id = data[0]["bookingid"] 

    url = f"https://restful-booker.herokuapp.com/booking/{booking_id}"
    response = requests.get(url)
    assert response.status_code == 200
    booking = response.json()
    assert isinstance(booking["firstname"], str)
    assert isinstance(booking["lastname"], str)
    assert isinstance(booking["totalprice"], int)
    assert "checkin" in booking["bookingdates"]
    assert "checkout" in booking["bookingdates"]


