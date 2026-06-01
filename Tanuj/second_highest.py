import request

response = request.get("https://fakestoreapi.com/products")

print(response.json())