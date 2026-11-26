
import requests
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

url = "https://api.open-meteo.com/v1/forecast?latitude=9.93&longitude=76.27&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m"

response = requests.get(url)
data = response.json()

df = pd.DataFrame(data["hourly"])

print(df)
print(df.describe())

st.title("Weather Data Analysis")

# Temperature chart
plt.figure(figsize=(10, 5))
plt.bar(df["time"], df["temperature_2m"])
plt.xlabel("Time")
plt.ylabel("Temperature")
plt.title("Temperature Chart")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# st.pyplot(plt.gcf())
plt.close()

# Humidity chart
plt.figure(figsize=(10, 5))
plt.bar(df["time"], df["relative_humidity_2m"])
plt.xlabel("Time")
plt.ylabel("Humidity")
plt.title("Humidity Chart")
plt.xticks(rotation=45)
plt.tight_layout()
# st.pyplot(plt.gcf())
plt.close()
