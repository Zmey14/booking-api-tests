import requests

# def test_get_201():
#     link = "https://restful-booker.herokuapp.com/booking"
#     response = requests.get(link)
#     # response.status_code
#     # response.text
#     # response.json()
#     # data = response.json()
#     # data["firstname"]
#     # response.headers["Content-Type"]

#     assert response.status_code == 200

def test_get():
    link = "https://restful-booker.herokuapp.com/booking"
    response = requests.get(link)
    data = response.json()
    for key in data:
        assert "bookingid" in key
    assert response.status_code == 200
    assert response.text != None
    



