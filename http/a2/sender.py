import requests
import time,random,json

url="https://temp-humid-ee660-default-rtdb.firebaseio.com/temperature.json"
while True:
    temp=random.randint(23,40)
    humd=random.randint(40,90)
    data={
        "temperature":temp,
        "humidity":humd
    }
    requests.post(url,json=data)
    print("send:",data)
    time.sleep(5)
