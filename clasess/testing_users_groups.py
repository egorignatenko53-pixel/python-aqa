import pytest
import requests
def test_users_groups():
   response = requests.get(
    "https://jsonplaceholder.typicode.com/users"
)

   assert response.status_code == 200

   data = response.json()

   first_group = 0
   second_group = 0
   third_group = 0


   for user in data:
        if 1 <= user["id"] <= 3:
            first_group += 1
        elif 4 <= user["id"] <= 6:
            second_group += 1
        else:
            third_group += 1  

   assert first_group == 3 
   assert second_group == 3 
   assert third_group == 4