import asyncio

from aiocoap import Context
from aiocoap import Message
from aiocoap import GET


async def main():

    protocol = await Context.create_client_context()

    request = Message(
        code=GET,
        uri="coap://127.0.0.1/temperature"
    )

    response = await protocol.request(request).response

    print("Response:", response.payload.decode())


if __name__ == "__main__":
    asyncio.run(main())