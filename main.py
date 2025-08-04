import asyncio
from server import mcp

# Import all tool modules to register their @mcp.tool decorators
import get_tools
import post_tools  

def main():
    """Run the FastMCP server"""
    mcp.run(transport="sse")

if __name__ == "__main__":
    main()