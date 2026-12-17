class APIclient:
    def __init__(self,base_url):
        self.base_url = base_url



dev_client =APIclient("https://dev.example.com")
test_client = APIclient("https://test.example.com")


print(dev_client.base_url)
print(test_client.base_url)