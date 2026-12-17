class ApiClient:
    pass
     
    
users_client = ApiClient()
posts_client = ApiClient()

print(isinstance(users_client, ApiClient))
print(isinstance(posts_client, ApiClient))