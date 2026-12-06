import asyncio
import json
import joblib
from aiocoap import Context, Message, GET

async def main():
    protocol = await Context.create_client_context()
    request = Message(code=GET, uri="coap://127.0.0.1:5683/weather")
    response = await protocol.request(request).response
    data = json.loads(response.payload.decode())

    for key, value in data.items():
        print(key, ":", value)

    try:
        model = joblib.load("model.pkl")
        x = [[data["temperature"], data["humidity"], data["precipitation"],
              data["cloud_cover"], data["wind_speed"],
              data["surface_pressure"]]]
        print("Prediction:", model.predict(x)[0])
    except FileNotFoundError:
        print("Run train.py first.")

if __name__ == "__main__":
    asyncio.run(main())
