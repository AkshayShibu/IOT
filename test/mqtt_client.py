import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "iotprotocols/test"


def on_connect(client, userdata, flags, rc):
    print("Connected with result code:", rc)

    client.subscribe(TOPIC)


def on_message(client, userdata, msg):
    print("Received:", msg.payload.decode())


client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)

client.loop_forever()