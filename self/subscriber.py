import paho.mqtt.client as mqtt

def message(client,userdata,msg):
    temp=int(msg.payload)
    print("Received:",temp)
    if temp>32:
        print("Warning temperature above 32C")
client=mqtt.Client()
client.username_pw_set("temp1234","temp1234")
client.tls_set()
client.connect("34e74d6f07414b55801c23a21679c2fe.s1.eu.hivemq.cloud",8883)
client.subscribe("temperature")
client.on_message=message
client.loop_forever()