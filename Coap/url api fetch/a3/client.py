import asyncio
import json
import streamlit as st
from aiocoap import *

async def get_data():
    client=await Context.create_client_context()
    request=Message(code=GET,uri="coap://127.0.0.1:5683/sensor")
    response=await client.request(request).response
    data=json.loads(response.payload.decode())
    return data

if st.button("Get Info"):
    asyncio.run(get_data())
    weather=data["weather"]
    air=data["air"]
    st.subheader("Temp")
    st.metric("temp:",str(weather["temperature_2m"]))
    st.metric("humid:",str(weather["relative_humidity_2m"]))
    st.subheader("Air")
    st.metric("cO:",str(air["carbon_monoxide"]))
    st.metric("NO2:",str(air["nitrogen_dioxide"]))
    st.metric("Ozone:",str(air["ozone"]))