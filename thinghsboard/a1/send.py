import paho.mqtt.client as mqtt
import time,random,json

token="VMpMQxQ8T1gHVHrfKBLD"
client=mqtt.Client()
client.username_pw_set(token)
client.connect("eu.thingsboard.cloud",1883)
client.loop_start()
while True:
    data={
        "temperature":random.randint(20,40),
        "humidity":random.randint(40,90)
    }
    client.publish("v1/devices/me/telemetry",json.dumps(data))
    print("Send:",data)
    time.sleep(5)
