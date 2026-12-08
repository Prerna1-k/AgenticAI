
from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("API Server")

# External API integration
BASE_URL = "https://jsonplaceholder.typicode.com"


@mcp.tool()
def get_user(user_id: int) -> dict:
    """Get user details using user ID."""

    response = requests.get(
        f"{BASE_URL}/users/{user_id}",
        timeout=10
    )
    response.raise_for_status()

    return response.json()


@mcp.tool()
def get_posts(user_id: int) -> list:
    """Get posts created by a user."""

    response = requests.get(
        f"{BASE_URL}/posts?userId={user_id}",
        timeout=10
    )
    response.raise_for_status()

    return response.json()


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
