#1、获取图片并保存
import requests

url = "https://c-ssl.dtstatic.com/uploads/blog/202405/03/73SmDPGxIeB0Gel.thumb.1000_0.jpg"
response = requests.get(url)
with open("data/1.jpg","wb") as file:
    file.write(response.content)
#加密
from urllib.parse import quote,unquote
s = quote("哈哈")
print(quote("哈哈"))
print(unquote(s))