import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

SERVERS = {
    "expense": {
        "transport": "streamable_http",
        "url": "https://used-indigo-lynx.fastmcp.app/mcp"
    }
}

async def main():
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()
    print(tools)

asyncio.run(main())