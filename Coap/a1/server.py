import asyncio
import random
from aiocoap import *
from aiocoap.resource import Resource,Site

class Sensor(Resource):
    async def render_get(self,request):
        temp=random.randint(20,40)
        humd=random.randint(40,90)
        data=f"{temp},{humd}"
        return Message(payload=data.encode())

async def main():
    root=Site()
    root.add_resource(["sensor"],Sensor())
    await Context.create_server_context(root,bind=("127.0.0.1", 5683))
    print("CoAP Server started")
    await asyncio.get_running_loop().create_future()
asyncio.run(main())