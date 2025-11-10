a='http://localhost:8081/mcp?pirate_mode=1'
from fastmcp import Client
import asyncio
client = Client(a)

async def main():
    async with client:
        result = await client.call_tool("hello", {"name": "John"})
        print(result.content[0].text)

asyncio.run(main())