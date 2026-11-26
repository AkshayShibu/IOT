
import asyncio
import json
from aiocoap import *
import streamlit as st

st.title("Env monitoring")

async def get_data():

    client = await Context.create_client_context()

    request = Message(
        code=GET,
        uri="coap://127.0.0.1:5683/enviornment"
    )

    response = await client.request(request).response

    result = response.payload.decode()

    if not result:  
        raise Exception("Server returned empty data. Please click again.")

    data = json.loads(result)

    return data


if st.button("Get Environmental Data"):

    try:
        data = asyncio.run(get_data())

        if "error" in data:
            st.error(data["error"])

        else:
            weather = data["weather"]
            air = data["air"]

            st.subheader("Weather")

            st.metric("Temperature", str(weather["temperature_2m"]) + " °C")
            st.metric("Humidity", str(weather["relative_humidity_2m"]) + " %")
            st.write("Weather Code:", weather["weather_code"])

            st.subheader("Air Quality")

            st.metric("PM10", str(air["pm10"]))
            st.metric("PM2.5", str(air["pm2_5"]))
            st.metric("CO", str(air["carbon_monoxide"]))
            st.metric("NO2", str(air["nitrogen_dioxide"]))
            st.metric("Ozone", str(air["ozone"]))
            st.metric("EU AQI", str(air["european_aqi"]))

    except Exception as e:
        st.error("Error: " + str(e))
