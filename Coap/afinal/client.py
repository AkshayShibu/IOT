import asyncio
from aiocoap import *
import streamlit as st

st.title("IoT Monitor")

async def get_data():
    client=await Context.create_client_context()
    request=Message(code=GET,
                     uri="coap://127.0.0.1:5683/sensor")
    response=await client.request(request).response
    temp,hum=map(int,response.payload.decode().split(","))
    return temp,hum

if st.button("Get Data"):
    temp,hum=asyncio.run(get_data())
    st.metric("Temperture:",str(temp))
    st.metric("Humidity:",str(hum))

