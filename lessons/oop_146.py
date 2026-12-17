class APIclient:
    base_url = "https://jsonplaceholder.typicode.com"

    def send_request(self):
        print("Отправляем запрос")


client = APIclient()

print(client.base_url)
client.send_request()