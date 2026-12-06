import asyncio 
import streamlit as st
from aiocoap import *
from aiocoap.resource import Resource,Site

st.title("Iot Monitor")
async def get_data():
    client=await Context.create_client_context()
    request=Message(code=GET,
                           uri="coap://127.0.0.1:5683/sensor")
    response=await client.request(request).response
    temp,hum=map(int,response.payload.decode().split(","))
    return temp,hum

if st.button("Get data"):
    temp,hum=asyncio.run(get_data())
    st.metric("Temperature:",str(temp))
    st.metric("humidity:",str(hum))
    