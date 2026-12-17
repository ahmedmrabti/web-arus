import requests
url="https://www.tunisianet.com.tn/pc-portable-tunisie/71265-pc-portable-thomson-n14i310-i3-10110u-8-go-256-go-ssd-windows-11.html"
res=requests.get(url,timeout=15)
print(res.status_code)
print(res.url)
print(res.text)
