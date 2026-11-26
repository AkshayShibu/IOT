import asyncio
import requests,json
from aiocoap import *
import streamlit as st

st.title("Env monitoring")

async def get_data():
    client=await Context.create_client_context()
    request=Message(code=GET,uri="coap://127.0.0.1:5683/env")
    response=await client.request(request).response
    data=json.loads(response.payload.decode())
    return data

if st.button("Get Data"):
    data=asyncio.run(get_data())
    weather=data["w"]
    air=data["a"]
    st.subheader("Weather")
    st.metric("Temperature:",weather["temperature_2m"])
    st.metric("Huidity:",weather["relative_humidity_2m"])
    st.write("weathr code:",weather["weather_code"])

    st.subheader("Air")
    st.metric("pm10:",air["pm10"])
    st.metric("pm2_5:",air["pm2_5"])
    st.metric("co:",air["carbon_monoxide"])
    st.metric("no2:",air["nitrogen_dioxide"])
    st.metric("o:",air["ozone"])
    st.metric("aqi:",air["european_aqi"])


