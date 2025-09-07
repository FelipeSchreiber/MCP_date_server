from mcp.server.fastmcp import FastMCP
from date_function import CurrentDateFunction

mcp = FastMCP("current_date_server")

@mcp.tool()
def current_date():
    date_function = CurrentDateFunction()
    return date_function.get_current_date()

if __name__ == "__main__":
    mcp.run(transport='stdio')