import paho.mqtt.client as mqtt
import time
import json
import random

token = "qMutCGnS6P5TOAnBxGCz"

def on_connect(client, userdata, flags, reason_code, properties):
    print("Connection status:", reason_code)

def on_disconnect(client, userdata, disconnect_flags, reason_code, properties):
    print("Disconnected! Reason:", reason_code)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(token)

client.on_connect = on_connect
client.on_disconnect = on_disconnect

client.connect("eu.thingsboard.cloud", 1883, 60)
client.loop_start()

while True:
    if client.is_connected():
        data = {
            "temperature": random.randint(22, 40),
            "humidity": random.randint(42, 90)
        }

        msg = client.publish(
            "v1/devices/me/telemetry",
            json.dumps(data)
        )

        print("Send:", data, "| Status:", msg.rc)

    else:
        print("Waiting for ThingsBoard connection...")

    time.sleep(5)