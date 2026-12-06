import paho.mqtt.client as mqtt
import time
import random

client=mqtt.Client()
client.username_pw_set("hello123","hello123")
client.tls_set()
client.connect("79783d91bd1c42138687ed1835cc707c.s1.eu.hivemq.cloud",8883)

while True:
    temp=random.randint(22,42)
    client.publish("temp",temp)
    print("Sent:",temp)
    time.sleep(5)
