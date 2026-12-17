class APIclient:
    def __init__(self,base_url):
        self.base_url = base_url




    def show_url(self):
        print(self.base_url)



dev_client =APIclient("https://dev.example.com")
test_client = APIclient("https://test.example.com")


dev_client.show_url()
test_client.show_url()