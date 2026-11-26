import asyncio
import json,requests
from aiocoap import *
from aiocoap.resource import Resource,Site

air="https://air-quality-api.open-meteo.com/v1/air-quality?latitude=10.0159&longitude=76.3419&current=pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,ozone,european_aqi"
weather="https://api.open-meteo.com/v1/forecast?latitude=10.0159&longitude=76.3419&current=temperature_2m,relative_humidity_2m,weather_code"
firebase="https://weather-air-696da-default-rtdb.firebaseio.com/enviornment.json"

class Enviornment(Resource):
    async def render_get(self,request):
        weather_data=requests.get(weather).json()
        air_data=requests.get(air).json()
        data={
            "weather":weather_data["current"],
            "air":air_data["current"]
        }
        requests.post(firebase,json=data)
        print("data:",data)
        return Message(code=CONTENT,payload=json.dumps(data).encode())

async def main():
    root=Site()
    root.add_resource(["enviornment"],Enviornment())
    await Context.create_server_context(root,bind=("127.0.0.1",5683))
    print("Coap satrted")
    await asyncio.get_running_loop().create_future()
asyncio.run(main())