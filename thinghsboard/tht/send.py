import paho.mqtt.client as mqtt
import time,random,json

token="rXNraf0lwfbA4nUe8hd9"
def on_connect(client, userdata, flags, rc):
    print("Connected:", rc)
client=mqtt.Client()
client.username_pw_set(token)
client.connect("eu.thingsboard.cloud",1883,60)
client.loop_start()
while True:
    data={
        "temperature":random.randint(20,40),
        "humidity":random.randint(42,90)
    }
    result=client.publish("v1/devices/me/telemetry",json.dumps(data))
    print("sEnd:",data)
    print("Status:",result.rc)
    time.sleep(5)
