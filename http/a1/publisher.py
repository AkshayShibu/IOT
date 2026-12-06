import requests
import random
import time 

url="https://edwrexucndcbatkvvvwe.supabase.co/rest/v1/temp recorder"
key="sb_publishable_VjB12zHFK2ATNz00CQp1Gw_xZIhOvT9"

while True:
    temp=random.randint(22,42)
    requests.post(url,headers={"apikey":key},json={"temperature":temp})
    print("Sent:",temp)
    time.sleep(5)
