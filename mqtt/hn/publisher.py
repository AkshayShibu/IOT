import paho.mqtt.client as mqtt
import time,random,json

client=mqtt.Client()
client.username_pw_set("temp1234","temp1234")
client.tls_set()
client.connect("0162c26678c746c5acebd826cdd3f4d1.s1.eu.hivemq.cloud",8883)

while True:
    data={
        "temperature":random.randint(23,40),
        "humidity":random.randint(40,90)
    }
    client.publish("temperature",json.dumps(data))
    print("Send:",data)
    time.sleep(5)
    