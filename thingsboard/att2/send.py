import paho.mqtt.client as mqtt
import random
import time 
import json

token="BYg1bPMDLs07WPGVQfx8"
client=mqtt.Client()
client.username_pw_set(token)
client.connect("eu.thingsboard.cloud",1883,60)
while True:
    temp=random.randint(25,42)
    data={"temperature":temp}
    result=client.publish("v1/devices/me/telemetry",json.dumps(data))
    print("Sent:",temp,"Received:",result.rc)
    time.sleep(5)