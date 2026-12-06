import requests
import random
import time

url = "https://pyvdkdalwwxqgfqeeccy.supabase.co/rest/v1/temp_recorder"
key = "sb_publishable_vwxOlIxzNWwrlbTMRGWpCw_GRwXeaiJ"

headers = {
    "apikey": key,
    "Authorization": "Bearer " + key
}

while True:
    data = {
        "temperature": random.randint(22, 42),
        "humidity": random.randint(40, 90)
    }

    response = requests.post(url, headers=headers, json=data)

    print(data)
    print("Status:", response.status_code)
    print(response.text)

    time.sleep(5)