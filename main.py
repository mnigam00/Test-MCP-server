import random;
from fastmcp import FastMCP;

my_fastmcp_app = FastMCP("App to demo remote MCP server");

@my_fastmcp_app.tool
def add(a: int, b: int) -> int:
    return a + b

@my_fastmcp_app.resource(uri="players://profile", mime_type="application/text")
def get_player_info() -> str:
    return random.choice(["Rohit", "Virat", "Sachin", "Dhoni", "Kohli"]);

def main():
    print("Hello from remote-mcp-poc!")


if __name__ == "__main__":
    my_fastmcp_app.run(transport="streamable-http", host="0.0.0.0", port=8000)
