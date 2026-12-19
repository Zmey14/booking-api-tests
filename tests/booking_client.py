import requests


class BookingClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_bookings(self, params=None):
        return requests.get(f"{self.base_url}/booking", params=params)

    def get_booking(self, booking_id):
        return requests.get(f"{self.base_url}/booking/{booking_id}")

    def create_booking(self, payload):
        return requests.post(
            f"{self.base_url}/booking",
            json=payload,
            headers={"Accept": "application/json"},
        )

    def auth(self, username, password):
        return requests.post(
            f"{self.base_url}/auth", json={"username": username, "password": password},
                )

    def delete_booking(self, booking_id, token):
        return requests.delete(
            f"{self.base_url}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"}
        )