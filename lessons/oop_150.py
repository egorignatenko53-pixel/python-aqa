class APIclient:
    def __init__(self,token):
        self.__token = token


    def get_token(self):
        return self.__token


client = APIclient("test_token_123")
client1 = APIclient("token_123")

print(client.get_token())
print(client1.get_token())