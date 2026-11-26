import requests
import random,time,json

url="https://temp-humid-ee660-default-rtdb.firebaseio.com/temperature.json"

while True:
    temp=random.randint(23,42)
    hum=random.randint(40,90)
    data={
        "temperature":temp,
        "humidity":hum
    }
    requests.post(url,json=data)
    print("Temperature:",temp)
    print("Humidity:",hum)
    time.sleep(5)


