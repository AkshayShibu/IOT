import requests
import random
import time,json

url="https://temperature-mp-default-rtdb.asia-southeast1.firebasedatabase.app/temperature.json"

while True:
    temp=random.randint(22,42)
    requests.post(url,json={"temperature":temp})
    print("Sent:",temp)
    time.sleep(5)