import paho.mqtt.client as mqtt
import random
import time

client=mqtt.Client()
client.username_pw_set("hello123","hello123")
client.tls_set()
client.connect("d481b5e5b33c447fb4f7c012648b7431.s1.eu.hivemq.cloud",8883)
while True:
    temp=random.randint(22,42)
    client.publish("temperature",temp)
    print("Sent:",temp)
    time.sleep(5)

