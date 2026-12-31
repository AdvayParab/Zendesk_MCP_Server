"""Native MCP server exposing the implemented Zendesk ticket tools."""
from fastmcp import FastMCP
from tools.create_ticket import create_ticket
from tools.update_ticket import update_ticket
from tools.get_ticket import get_ticket

app = FastMCP("zendesk-server")
app.tool(description="Create a new support ticket")(create_ticket)
app.tool(description="Update a ticket status and optional comment")(update_ticket)
app.tool(description="List support tickets (up to 100 in the tool response)")(get_ticket)

if __name__ == "__main__":
    app.run(transport="http", host="127.0.0.1", port=8000, path="/mcp")
