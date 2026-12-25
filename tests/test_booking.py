import pytest

from config import BASE_URL
from booking_client import BookingClient

# def test_something(token):        # pytest видит параметр token → вызывает фикстуру token()
#     print(token)                  # здесь уже готовая строка токена



def test_get_200_json_not_empty(client: BookingClient):
    response = client.get_bookings()
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    for booking in data:
        assert "bookingid" in booking


def test_get_booking_by_id_returns_booking_detail(booking_id: int, client: BookingClient):
    response = client.get_booking(booking_id)
    assert response.status_code == 200
    booking = response.json()
    assert isinstance(booking["firstname"], str)
    assert isinstance(booking["lastname"], str)
    assert isinstance(booking["totalprice"], int)
    assert "checkin" in booking["bookingdates"]
    assert "checkout" in booking["bookingdates"]


def test_create_and_check_post(booking_payload: dict, cleanup_bookings: list, client: BookingClient):
    response = client.create_booking(booking_payload)
    assert response.status_code == 200
    data = response.json()
    booking_id = data["bookingid"]
    cleanup_bookings.append(booking_id)
    assert isinstance(data["bookingid"], int)
    assert data["booking"] == booking_payload
    get_response = client.get_booking(booking_id)
    assert get_response.status_code == 200
    data_created = get_response.json()
    assert booking_payload == data_created



def test_delete_booking_removes_it(client: BookingClient, booking_id: int, token: str):   
    delete_response = client.delete_booking(booking_id, token)
    assert delete_response.status_code == 201
    assert client.get_booking(booking_id).status_code == 404


def test_delete_booking_without_token(booking_id: int, client: BookingClient):
    delete_response = client.delete_booking(booking_id)
    assert delete_response.status_code == 403
    get_response = client.get_booking(booking_id)
    assert get_response.status_code == 200


def test_delete_with_invalid_token_returns_403_and_keeps_booking(booking_id: int, client: BookingClient):
    delete_response = client.delete_booking(booking_id, token="invalid-token")
    assert delete_response.status_code == 403
    get_response = client.get_booking(booking_id)
    assert get_response.status_code == 200


@pytest.mark.parametrize("nonexistent_id", [999999, 0, -1])
def test_get_nonexistent_booking_returns_404(client: BookingClient, nonexistent_id: int):
    response = client.get_booking(nonexistent_id)
    assert response.status_code == 404


@pytest.mark.parametrize("invalid_id", ["abc", 
                                        pytest.param(
                                            "1.5", 
                                            marks=pytest.mark.xfail(reason="BUG: сервер отбрасывает дробную часть id", strict=True),
                                                     ),
])
def test_get_booking_with_invalid_id_returns_404(client: BookingClient, invalid_id: str):
    response = client.get_booking(invalid_id) # type: ignore
    assert response.status_code == 404


@pytest.mark.parametrize("username, password", [
    ("admin", "wrong"),
    ("wrong", "password123"),
    ("", ""),
], ids=["wrong-password", "wrong-username", "empty-credentials"])
def test_auth_with_bad_credentials_returns_no_token(client: BookingClient, username: str, password: str):
    response = client.auth(username, password)
    assert response.status_code == 200
    assert "token" not in response.json()


def test_auth_with_valid_credentials_returns_token(client: BookingClient):
    """Правильные логин и пароль возвращают непустой строковый токен."""
    response = client.auth("admin", "password123")
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert isinstance(data["token"], str)
    assert len(data["token"]) > 0



@pytest.mark.parametrize("search_fields", [
    ["firstname"],
    ["lastname"],
    ["firstname", "lastname"],
], ids = ["by-firstname", "by-lastname", "by-both"])
def test_look_for_booking_by_filter(client: BookingClient, booking_id: int, booking_payload: dict, search_fields: dict):
    search_params = {}
    print("запуск, поля:", search_fields)       # перед циклом
    for field in search_fields:
        search_params[field] = booking_payload[field]
    print("  собрал:", search_params)            # после цикла
    search_response = client.get_bookings(params=search_params)
    assert search_response.status_code == 200
    data = search_response.json()
    ids = []
    for booking in data:
        ids.append(booking["bookingid"])
    assert booking_id in ids