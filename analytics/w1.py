import pandas as pd
import requests
import matplotlib.pyplot as plt
import streamlit as st

url="https://api.open-meteo.com/v1/forecast?latitude=9.93&longitude=76.27&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

response=requests.get(url)
data=response.json()

df=pd.DataFrame([data["current"]])

print(df)
print(df.describe())
print("Max Tmp:",df["temperature_2m"].max())

plt.figure(figsize=(10,5))
plt.bar(["Temperature"],[df["temperature_2m"][0]])
st.pyplot(plt.gcf())