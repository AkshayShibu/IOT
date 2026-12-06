import asyncio
from aiocoap import *
from aiocoap.resource import Resource,Site
import requests

weather_url="https://api.open-meteo.com/v1/forecast?latitude=10.0159&longitude=76.3419&current=temperature_2m,relative_humidity_2m,weather_code"
air_url="https://air-quality-api.open-meteo.com/v1/air-quality?latitude=10.0159&longitude=76.3419&current=pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,ozone,european_aqi"
url="https://weather-air-696da-default-rtdb.firebaseio.com/sensor.json"

class Sensor(Resource):
    async def render_get(self,request):
        weather=request.get(weather_url).json()
        air=request.get(air_url).json()
        data={
            "weather":weather["current"],
            "air":air["current"]
        }
        request.post(url,json=data)
        return Message(payload=json.dumps(data).encode())

async def main():
    root=Site()
    root.add_resource(["sensor"],Sensor())
    await Context.create_server_context(root,bind=("127.0.0.1",5683))
    print("CoaP live")
    await asyncio.get_running_loop().create_future()
asyncio.run(main())
