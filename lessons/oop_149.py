class ApiClient:
    def requests(self):
        print("Отправляем запрос")


class UsersApi(ApiClient):
    def get_users(self):
        print("Получаем пользователей")



client = UsersApi()

client.requests()
client.get_users()