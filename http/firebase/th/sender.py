import requests
import time,random,json

url="https://temp-hum-2d77d-default-rtdb.firebaseio.com/temperature.json"

while True:
    temp=random.randint(27,42)
    hum=random.randint(42,90)
    data={
        "temperature":temp,
        "humidity":hum
    }
    requests.post(url,json=data)
    print("temp:",temp)
    print("humidity:",hum)
    time.sleep(5)
