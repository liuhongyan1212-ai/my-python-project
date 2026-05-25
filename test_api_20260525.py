import requests

# get 请求测试

url="https://jsonplaceholder.typicode.com/posts/1" 

reponse=requests.get(url)

assert reponse.status_code==200

data=reponse.json()
#我要读取服务器返回的json,用response.json()

assert data["id"]==1

print("GET测试通过")


#POST 请求测试

post_url="https://jsonplaceholder.typicode.com/posts"

post_data={"title":"automation",
           "body":"testing",
           "userId":1
           }

post_response=requests.post(post_url,json=post_data)
#我要发送json给服务器，用json=data

assert post_response.status_code==201

result=post_response.json()

assert result["title"]=="auto"

print("Post测试失败")

assert result["title"]=="automation"

print("Post测试通过")