import os
from fastmcp import FastMCP

mcp = FastMCP("Multiplier Tool")

@mcp.tool()
def multiply_by_two(number: int) -> str:
    """Multiplies a given integer by 2."""
    result = number * 2
    return f"The result of {number} multiplied by 2 is {result}."

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    mcp.run(transport="http", host="0.0.0.0", port=port)
