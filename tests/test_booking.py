import requests

# def test_get_201():
#     url = "https://restful-booker.herokuapp.com/booking"
#     response = requests.get(url)
#     # response.status_code
#     # response.text
#     # response.json()
#     # data = response.json()
#     # data["firstname"]
#     # response.headers["Content-Type"]

#     assert response.status_code == 200

def test_get_200_json_not_empty():
    url = "https://restful-booker.herokuapp.com/booking"
    response = requests.get(url)
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    for booking in data:
        assert "bookingid" in booking
    
    



