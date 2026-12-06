import paho.mqtt.client as mqtt

def message(client,userdata,msg):
    temp=int(msg.payload)
    print("Received:",temp)

    if temp>32:
        print("Warning temp above 32")

client=mqtt.Client()
client.username_pw_set("hello123","hello123")
client.tls_set()

client.connect("d481b5e5b33c447fb4f7c012648b7431.s1.eu.hivemq.cloud",8883)
client.subscribe("temperature")
client.on_message=message
client.loop_forever()