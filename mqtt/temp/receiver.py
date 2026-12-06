import paho.mqtt.client as mqtt
import requests,json

# url="https://temp-humid-ee660-default-rtdb.firebaseio.com/temperature.json"

def message(client,userdata,msg):
    data=json.loads(msg.payload)
    temp=data["temperature"]
    if temp>32:
        print("high temp")

client=mqtt.Client()
client.connect("localhost",1883)
client.subscribe("temperature")
client.on_message=message
client.loop_forever()