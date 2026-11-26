import asyncio
from aiocoap import *
import streamlit as st

st.title("Temp_humd monitor")
async def get_data():
    client=await Context.create_client_context()
    request=Message(code=GET,uri="coap://127.0.0.1:5683/sensor")
    response=await client.request(request).response
    temp,humd=map(int,response.payload.decode().split(","))
    return temp,humd

if st.button("GEt info"):
    temp,humd=asyncio.run(get_data())
    st.metric("Temp:",str(temp))
    st.metric("Humidity:",str(humd))