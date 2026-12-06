import paho.mqtt.client as mqtt
import random
import time
import json

TOKEN = "RaWKKZ29la44e4KWGJ0k"

client = mqtt.Client()
client.username_pw_set(TOKEN)

client.connect("eu.thingsboard.cloud", 1883, 60)

while True:
    temp = random.randint(27, 45)

    data = {"temperature": temp}

    result = client.publish(
        "v1/devices/me/telemetry",
        json.dumps(data)
    )

    print("Sent:", temp, "Result:", result.rc)

    time.sleep(2)