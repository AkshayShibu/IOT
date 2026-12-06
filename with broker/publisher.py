import paho.mqtt.client as mqtt
import random
import time 

client=mqtt.Client()
client.username_pw_set("temp1234","temp1234")
client.tls_set()

client.connect("34e74d6f07414b55801c23a21679c2fe.s1.eu.hivemq.cloud",8883)

while True:
    temp=random.randint(20,40)
    client.publish("temperature",temp)
    print("Sent:",temp)
    time.sleep(5)