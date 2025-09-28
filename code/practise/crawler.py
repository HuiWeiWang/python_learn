#1、获取图片并保存
import requests

url = "https://m804.music.126.net/20250921201003/acdc8a2ee0dbe98173aac12cae8e416f/jdyyaac/obj/w5rDlsOJwrLDjj7CmsOj/62665481497/3018/7807/a018/9e9515b7b2ea78dbb65384170b1cf64e.m4a?vuutv=+dTDfNTIofSP91RsCVN3yOMSuVSwqvLHSE20OIxyX448/5Fpnvp0v9Tp80xbd+fgoxiE2n5D76Y+Xa1L1ZgnaeFpLN5bbe34m7Ueokd6NDc=&authSecret=000001996c1781bc175a0a3b1d8117ad&cdntag=bWFyaz1vc193ZWIscXVhbGl0eV9leGhpZ2g"
response = requests.get(url)
with open("../data/霸王别姬.mp4", "wb") as file:
    file.write(response.content)
#加密
from urllib.parse import quote,unquote
s = quote("哈哈")
print(quote("哈哈"))
print(unquote(s))

