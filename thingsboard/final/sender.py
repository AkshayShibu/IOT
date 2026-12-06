import paho.mqtt.client as mqtt
import random 
import time
import json

token="pUgENTL27s4V2czG6PhH"

client=mqtt.Client()
client.username_pw_set(token)
client.connect("eu.thingsboard.cloud",1883,60)
while True:
    temp=random.randint(25,40)
    data={"temperature":temp}
    result=client.publish(
        "v1/devices/me/telemetry",
        json.dumps(data))
    print("Sent:",temp,"Result:",result.rc)
    time.sleep(5)