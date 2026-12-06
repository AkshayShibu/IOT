import asyncio

from aiocoap import Context
from aiocoap import Message
from aiocoap.resource import Resource, Site


class TemperatureResource(Resource):

    async def render_get(self, request):
        payload = b"Temperature: 25 C"

        return Message(
            payload=payload
        )


async def main():

    root = Site()

    root.add_resource(
        ["temperature"],
        TemperatureResource()
    )

    await Context.create_server_context(root)

    print("CoAP server running...")

    await asyncio.get_running_loop().create_future()


if __name__ == "__main__":
    asyncio.run(main())