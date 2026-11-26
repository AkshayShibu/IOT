import asyncio
import json
import requests
from aiocoap import Context, Message
from aiocoap.resource import Resource, Site

URL = ("https://api.open-meteo.com/v1/forecast"
       "?latitude=9.93&longitude=76.27"
       "&current=temperature_2m,relative_humidity_2m,precipitation,"
       "cloud_cover,wind_speed_10m,surface_pressure")

class Weather(Resource):
    async def render_get(self, request):
        current = requests.get(URL).json()["current"]
        data = {
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "precipitation": current["precipitation"],
            "cloud_cover": current["cloud_cover"],
            "wind_speed": current["wind_speed_10m"],
            "surface_pressure": current["surface_pressure"]
        }
        return Message(payload=json.dumps(data).encode())

async def main():
    root = Site()
    root.add_resource(["weather"], Weather())
    await Context.create_server_context(root, bind=("127.0.0.1", 5683))
    print("Weather CoAP server running...")
    await asyncio.get_running_loop().create_future()

if __name__ == "__main__":
    asyncio.run(main())
