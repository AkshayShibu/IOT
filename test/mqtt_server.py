import paho.mqtt.client as mqtt
import time

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "iotprotocols/test"


client = mqtt.Client()

client.connect(BROKER, PORT)

while True:
    message = "Hello from MQTT"

    client.publish(TOPIC, message)

    print("Published:", message)

    time.sleep(2)