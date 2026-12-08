
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient


async def main():

    # Connect to MCP server
    client = MultiServerMCPClient({
        "api_server": {
            "transport": "http",
            "url": "http://localhost:8000/mcp"
        }
    })

    # Discover all tools from MCP server
    tools = await client.get_tools()

    print("===== AVAILABLE TOOLS =====")

    for tool in tools:
        print(tool.name)
        print(tool.description)

    # Find get_user tool
    get_user_tool = next(
        tool for tool in tools
        if tool.name == "get_user"
    )

    # Execute the tool
    result = await get_user_tool.ainvoke({
        "user_id": 1
    })

    print("\n===== API RESPONSE =====")
    print(result)


asyncio.run(main())
