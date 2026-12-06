import paho.mqtt.client as mqtt

def message(client,userdata,msg):
    temp=int(msg.payload)
    print("Received:",temp)
    if temp>32:
        print("Warning temp greater than 32C")

client=mqtt.Client()
client.username_pw_set("hello123","hello123")
client.tls_set()
client.connect("79783d91bd1c42138687ed1835cc707c.s1.eu.hivemq.cloud",8883)

client.subscribe("temp")
client.on_message=message
client.loop_forever()