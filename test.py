import requests

url = "http://127.0.0.1:8000/predict"
files = {'file': open('1.jpg', 'rb')}
resp = requests.post(url, files=files)
print(resp.text)   # 预期返回 "ok"
