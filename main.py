from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Multiply Server")

@mcp.tool()
def multiply_by_4(number: int) -> int:
    return number * 4

app = mcp.streamable_http_app()