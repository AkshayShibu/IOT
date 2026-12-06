import requests
import random
import time 
import json

url="https://temp-9c699-default-rtdb.europe-west1.firebasedatabase.app/temperature.json"

while True:
    temp=random.randint(22,42)
    requests.post(url,json={"temperature":temp})
    print("Sent:",temp)
    time.sleep(5)
