import requests


class BookingClient:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url

    def get_bookings(self, params: dict | None = None) -> requests.Response:
        return requests.get(f"{self.base_url}/booking", params=params)

    def get_booking(self, booking_id: int) -> requests.Response:
        return requests.get(f"{self.base_url}/booking/{booking_id}")

    def create_booking(self, payload: dict) -> requests.Response:
        return requests.post(
            f"{self.base_url}/booking",
            json=payload,
            headers={"Accept": "application/json"},
        )

    def auth(self, username: str, password: str) -> requests.Response:
        return requests.post(
            f"{self.base_url}/auth", json={"username": username, "password": password},
                )

    def delete_booking(self, booking_id: int, token: str | None = None) -> requests.Response:
        headers = {}
        if token is not None:
            headers["Cookie"] = f"token={token}"
        return requests.delete(
            f"{self.base_url}/booking/{booking_id}",
            headers=headers,
    )