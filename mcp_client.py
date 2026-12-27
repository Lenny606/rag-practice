from click import prompt
from mcp.client.session import ClientSession
import asyncio
async def client():
    client = ClientSession("http://localhost:8000/mcp")

    async with client:
        tools = await client.list_tools()

        names = await client.call_tool("get_name_list")

        resource = await client.read_resource("file://name_list")

        prompt = await client.get_prompt("name_list_prompt", {})