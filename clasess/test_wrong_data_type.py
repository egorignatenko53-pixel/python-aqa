import requests



def test_bad_login():

    payload = {
        "email" : "eve.holt@reqres.in",
        "password" : 123456
    }


    response = requests.post(
        "https://reqres.in/api/login",
        json=payload
    )

    # assert response.status_code == 400 

    data = response.json()


    print("Статус:", response.status_code)
    print("Ответ:", data)