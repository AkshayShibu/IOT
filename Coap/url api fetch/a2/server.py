import asyncio 
import requests,json
from aiocoap import *
from aiocoap.resource import Resource,Site

weather="https://api.open-meteo.com/v1/forecast?latitude=10.0159&longitude=76.3419&current=temperature_2m,relative_humidity_2m,weather_code"
air="https://air-quality-api.open-meteo.com/v1/air-quality?latitude=10.0159&longitude=76.3419&current=pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,ozone,european_aqi"
url="https://weather-air-696da-default-rtdb.firebaseio.com/enviornment.json"


class Env(Resource):
    async def render_get(self,request):
        w=requests.get(weather).json()
        a=requests.get(air).json()
        data={
            "w":w["current"],
            "a":a["current"]
        }
        requests.post(url,json=data)
        print("Send:",data)
        return Message(payload=json.dumps(data).encode())

async def main():
    root=Site()
    root.add_resource(["env"],Env())
    await Context.create_server_context(root,
                                        bind=("127.0.0.1",5683))
    print("Cop erver created..")
    await asyncio.get_running_loop().create_future()
asyncio.run(main())