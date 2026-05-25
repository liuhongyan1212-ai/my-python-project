import requests
#导入这个库，不然没办法用post

url="https://jsonplaceholder.typicode.com/posts" 
#这个是专门用来练习的假API（免费测试接口）

data={"title":"test",
      "body":"automation",
      "userId":1
      }
#创建了一个字典，叫data，里面放了我们要提交给服务器的数据

response=requests.post(url,json=data)
#把url和data一起发送给服务器
#json=data的意思是：把这个字典以JSON的格式发送（这是现在最常见的提交数据方式）
#服务器返回的结果保存在变量response里

print(response.status_code)
#打印这次请求的状态码
#201 创建成功（POST请求成功通常返回这个）
#200 成功
#404 页面不存在
#500 服务器错误

print(response.json())
#把服务器返回的数据用JSON格式打印出来