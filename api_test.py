import requests
url="https://jsonplaceholder.typicode.com/posts/1" 
response=requests.get(url)
print(response.status_code)
print(response.json())
assert response.status_code==200
print("接口返回成功！")
data=response.json()
assert data["id"]==1
print(data["body"])
assert data["userId"]==1
print("sucess")