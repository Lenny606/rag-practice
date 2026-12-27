from mcp.server.fastmcp import FastMCP, Context

# MCP Server Configuration
SERVER_NAME = "TEST MCP SRVR"
SERVER_VERSION = "1.0.0"
SERVER_HOST = "localhost"
SERVER_PORT = 8000

mcp = FastMCP(SERVER_NAME)


@mcp.resource("file://name_list")
def get_name_list():
    """Get a list of names."""
    return {
        "name_list": ["John", "Jane", "Bob"]
    }

@mcp.tool("Create a new name list")
def create_name_list(name_list, ctx: Context):
    """Create a new name list."""
    ctx.info(f"Starting with data {name_list}")
    return {"name_list": name_list}


@mcp.prompt("Generate-name-list-prompt")
def name_list_prompt():
    """Prompt template for working with name lists."""
    return "You are a helpful assistant that manages name lists. You can retrieve existing name lists and create new ones. Use the available tools to help users manage their name lists effectively."


# Server configuration
if __name__ == "__main__":
    mcp.run()
