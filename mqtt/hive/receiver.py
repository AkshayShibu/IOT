import paho.mqtt.client as mqtt
import requests
import json

url="https://temp-humid-ee660-default-rtdb.firebaseio.com/temperature.json"

def message(client,userdata,msg):
    data=json.loads(msg.payload.decode())
    requests.post(url,json=data)
    print("Received:",data)
    print("Stored in firebase")

client=mqtt.Client()
client.username_pw_set("temp1234","temp1234")
client.tls_set()
client.connect("0162c26678c746c5acebd826cdd3f4d1.s1.eu.hivemq.cloud",8)
client.subscribe("temperature")
cleint.on_message-message
client.loop_forever()