import paho.mqtt.client as mqtt
import requests,json,time,random

client=mqtt.Client()
client.connect("localhost",1883)
while True:
    data={
        "temperature":random.randint(23,40),
        # "humidity":random.randint(40,90)
    }
    client.publish("temperature",json.dumps(data))
    print("Send:",data)
    time.sleep(5)
    