test_name = "User authorization"
status_code = 200
passed = True

print(test_name)
print(status_code)
print(passed)


total_tests = 50
passed_tests = 42
failed_tests = 8

totalfailed = total_tests - passed_tests
pass_rate = passed_tests / total_tests * 100

print(totalfailed)
print(pass_rate)


status_code = 404

if status_code == 200:
    print("Успешно")
elif status_code == 400:
    print("Ошибка клиента")
elif status_code == 500:
    print("Ошибка сервера")
else:
    print("Неизвестный статус")
    

status_code = 200
response_time = 3.5

if status_code == 200 and response_time < 2:
    print("Тест пройден")
elif status_code == 200 and response_time >= 2:
    print("Медленный тест")
elif status_code != 200:
    print("Ошибка API")
    
    
status_code = 201

if status_code == 200 or status_code == 201:
    print("Регистрация успешна")
else:
    print("Ошибка регистрации")
    
    
status_code = 200
token_received = True

if (status_code == 200 or status_code == 201) and token_received:
    print("Авторизация успешна")
else:
    print("Ошибка Авторизации")
    
    
status_code = 200
response_time = 1.8
token_received = True

if (status_code == 200 or status_code == 201) and token_received and response_time < 2:
    print("Тест пройден")
elif (status_code == 200 or status_code == 201) and token_received and response_time >= 2:
    print("Медленный тест")
elif not token_received :
    print("Ошибка авторизации")
else:
    print("Ошибка API")
    
    
status_codes = [200, 201, 404, 500, 200]

status_codes[2] = 200
status_codes.append(403)
status_codes.remove(500)
print(status_codes)


status_codes = [200, 201, 404, 500, 403]
allowed_statuses = [200, 201]

for status in status_codes:
    if status in allowed_statuses:
        print(status,"Допустимый статус")
    else:
        print(status,"Недопустимый статус")
        
        
users = [101, 102, 103, 104, 105]
blocked_users = [103, 105]

for user in users:
    if user not in blocked_users:
        print("Доступ разрешён")
    else:
        print("Доступ запрещён")
        
        
user = {
    
    "id" : 205,
    "username" : "tester",
    "age" : 25,
    "is_active" : True
}

print(user["username"])
print(user["age"])
print(user["is_active"])


user = {
    "id": 205,
    "username": "tester",
    "age": 25,
    "is_active": False
}

user["is_active"] = True
user["age"] = 26
user["role"] = "QA"
print(user)



user = {
    "username": "tester",
    "role": "admin",
    "is_active": True
}

if user["role"] == "admin" and user["is_active"]:
    print("полный доступ")
elif user["role"] == "manager" and user["is_active"]:
    print("Ограниченный доступ")
elif not user["is_active"]:
    print("Доступ заблокирован")
else:
    print("Недостаточно прав")
    
    
users = [
    {"id": 1, "name": "Alex", "is_active": True},
    {"id": 2, "name": "John", "is_active": False},
    {"id": 3, "name": "Maria", "is_active": True},
    {"id": 4, "name": "Kate", "is_active": False}
]

for user in users:
    if user["is_active"]:
        print(user["name"], "Активен")
    else:
        print(user["name"],"Неактивен")
        

users = [
    {"id": 1, "name": "Alex", "is_active": True},
    {"id": 2, "name": "John", "is_active": False},
    {"id": 3, "name": "Maria", "is_active": True},
    {"id": 4, "name": "Kate", "is_active": False},
    {"id": 5, "name": "Mike", "is_active": True}
]

active_count = 0
inactive_count = 0

for user in users:
    if user["is_active"]:
        active_count += 1
    else:
        inactive_count += 1
        
print(active_count)
print(inactive_count)


def check_api(status_code):
    if status_code == 200:
        print("API работает")
    elif status_code == 400:
        print("Ошибка клиента")
    elif status_code == 500:
        print("ошибка сервера")
    else:
        print("неизвестная ошибка")
        
check_api(200)
check_api(400)
check_api(500)

def is_successful(status_code):
    if status_code == 200:
        return True
    elif status_code == 201:
        return True
    else:
        return False
    
result = is_successful(200)
result1 =is_successful(201)
result2 =is_successful(500)

print(result)
print(result1)
print(result2)



def check_api(status_code, response_time):
    if status_code == 200 and response_time < 2:
        return True
    else:
        return False
    
result = check_api(200,1.8)
result1 =check_api(200,2)
result2 =check_api(200,2.1)

print(result)
print(result1)
print(result2)

print()
status_codes = [200, 500, 201, 404, 200]

def is_successful(status_code):
    if status_code == 200 or status_code == 201:
        return True
    else:
        return False
    
results = []

for status in status_codes:
    result = is_successful(status)
    results.append(result) 
print(results)


status_codes = [200, 500, 201, 404, 200, 500, 201]

def is_successful(status_code):
    if status_code == 200 or status_code == 201:
        return True
    else:
        return False
    
passed_tests = 0
failed_tests = 0

for status in status_codes:
    result = is_successful(status)
    if result:
        passed_tests += 1
    else:
        failed_tests += 1

print(passed_tests)
print(failed_tests)




user = {
    "id": 101,
    "username": "tester",
    "is_active": True
}

print(user.get("username"))
print(user.get("age",0))
print(user.get("phone","Не указан"))


api_response = {
    "status": 200,
    "message": "Success",
    "user_id": 105
}

print(api_response.get("status"))
print(api_response.get("message"))
print(api_response.get("username","Anonymous"))
print(api_response.get("email","Email отсутствует"))



def get_user_role(user):
    if user.get("role"):
        return user["role"]
    else:
        return "Guest"
    
    
    
user1 = {"username": "tester", "role": "admin"}
user2 = {"username": "john"}


response = {
    "status": 200,
    "username": "Egor",
    "token": "abc123",
    "is_active": True
}

def check_authorization(response):
    if response["status"] == 200 and response["token"] and response["is_active"]:
        return True
    else:
        return False
    
result = check_authorization(response)
print(result)


print()

response1 = {
    "status": 200,
    "token": "abc123",
    "is_active": True
}

response2 = {
    "status": 200,
    "token": "",
    "is_active": True
}

response3 = {
    "status": 500,
    "token": "abc123",
    "is_active": True
}

response4 = {
    "status": 200,
    "token": "abc123",
    "is_active": False
}


def check_authorization(response):
    if response["status"] == 200 and response["token"] and response["is_active"]:
        return True
    else:
        return False
    
result = check_authorization(response1)
result1 = check_authorization(response2)
result2 = check_authorization(response3)
result3 = check_authorization(response4)


print(result)
print(result1)
print(result2)
print(result3)


print()
response = {
    "status": 201,
    "user_id": 105,
    "username": "tester",
    "is_active": True
}

def check_registration(response):
    if response["status"] == 201 and response["user_id"] > 0 and response["username"] and response["is_active"]:
        return True
    else:
        return False
    
result = check_registration(response)
print(result)



status_codes = [200, 500, 201, 404, 200, 403, 201]

new = [status for status in status_codes if status == 200 or status ==201]
print(new)


response_times = [0.5, 1.2, 2.5, 0.8, 3.1, 1.7]

new = [time for time in response_times if time < 2]
new1 = [time * 1000 for time in response_times if time < 2]
print(new)
print(new1)


response_times = [0.4, 1.8, 2.5, 0.9, 3.2, 1.1]
slow_responses = [response * 1000 for response in response_times if response >= 2]
print(slow_responses)



status_codes = [200, 200, 201, 404, 500, 404, 200, 201]

unique_statuses = set(status_codes)

print(unique_statuses)
print(len(unique_statuses))

expected_statuses = [200, 201, 404]
actual_statuses = [200, 201, 500]
set_a = set(expected_statuses)
set_b = set(actual_statuses)

al = set_a & set_b
sa = set_b - set_a

print(al)
print(sa)


expected = [200, 201, 202, 404]
actual = [200, 201, 500, 404]

set_a = set(expected)
set_b = set(actual)

al = set_a & set_b
af = set_a - set_b

print(al)
print(af)



status_codes = [200, 500, 201, 404, 200, 403, 201]

result = list(filter(lambda status: status == 200 or status == 201 , status_codes))

successful_codes = result

print(successful_codes)


response_times = [0.5, 1.2, 2.5, 0.8, 3.1, 1.7]

fast_responses = list(filter(lambda time : time < 2, response_times))

print(fast_responses)


response_times = [4.5, 1.2, 3.8, 0.5, 2.1]

sorted_time = sorted(response_times)
revers = sorted(response_times,reverse=True)

print(sorted_time)
print(revers)

responses = [
    {"endpoint": "/users", "time": 1.5},
    {"endpoint": "/orders", "time": 0.8},
    {"endpoint": "/login", "time": 2.4},
    {"endpoint": "/products", "time": 1.1}
]

sorted_responses = sorted(responses, key=lambda response : response["time"])

print(sorted_responses)


responses = [
    {"endpoint": "/users", "time": 1.5, "status": 200},
    {"endpoint": "/orders", "time": 0.8, "status": 500},
    {"endpoint": "/login", "time": 2.4, "status": 200},
    {"endpoint": "/products", "time": 1.1, "status": 201},
    {"endpoint": "/payments", "time": 3.2, "status": 500}
]

successful = list(filter(lambda response : response["status"] == 200 or response["status"] == 201,responses))

successful_responses = sorted(successful, key=lambda response : response["time"])

print(successful_responses)