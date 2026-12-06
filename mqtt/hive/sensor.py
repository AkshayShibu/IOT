import paho.mqtt.client as mqtt
import random 
import time,json

client=mqtt.Client()
client.username_pw_set("temp1234","temp1234")
client.tls_set()

client.connect("0162c26678c746c5acebd826cdd3f4d1.s1.eu.hivemq.cloud",8883)

while True:
    temp=random.randint(25,42)
    hum=random.randint(40,90)
    data={
        "temperature":temp,
        "humidity":hum
    }
    client.publish("temperature",json.dumps(data))
    print("Sent:",data)
    time.sleep(5)