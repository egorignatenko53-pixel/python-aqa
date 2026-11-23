import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1"
)

data = response.json()

print("HTTP status:", response.status_code)
print(data["name"])
print(data["email"])
print(data["address"]["city"])
print(data["company"]["name"])

print()

response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1"
)

data = response.json()

assert response.status_code == 200
assert data["name"] == "Leanne Graham"
assert data["email"]
assert data ["email"] == "Sincere@april.biz"

print("Все проверки пройдены!!!")


print()

response = requests.get(
    "https://jsonplaceholder.typicode.com/users"
    )

data = response.json()
assert response.status_code == 200 
assert len(data) == 10 

for user in data:
    assert user["name"]
    assert user["email"]
    print(user)


