"""Exercise the MCP interface using fake ticket data and patched API calls."""
import asyncio
import os
import unittest
from unittest.mock import patch

# Explicit placeholders, not an actual Zendesk account.
os.environ.update(ZENDESK_SUBDOMAIN="example", ZENDESK_EMAIL="demo@example.com", ZENDESK_API_TOKEN="not-a-real-token")
from fastmcp import Client
from server import app

class ToolTests(unittest.TestCase):
    def test_mcp_tools(self):
        async def run():
            ticket = {"id": 42, "subject": "Demo support ticket", "status": "open", "priority": "normal"}
            async with Client(app) as client:
                self.assertEqual({t.name for t in await client.list_tools()}, {"create_ticket", "update_ticket", "get_ticket"})
                with patch("ticket_manager.post", return_value={"ticket": ticket}) as post:
                    result = await client.call_tool("create_ticket", {"employee_id": "demo@example.com", "subject": ticket["subject"], "description": "Synthetic test description."})
                    self.assertIn("SUCCESS", result.content[0].text)
                    self.assertEqual(post.call_args.args[1]["ticket"]["requester"]["email"], "demo@example.com")
                with patch("ticket_manager.post") as post:
                    result = await client.call_tool("create_ticket", {"employee_id": "demo@example.com", "subject": "bad", "description": "bad"})
                    self.assertIn("Validation failed", result.content[0].text)
                    post.assert_not_called()
                with patch("ticket_manager.put", return_value={"ticket": dict(ticket, status="solved")}):
                    result = await client.call_tool("update_ticket", {"ticket_id": 42, "status": "solved"})
                    self.assertIn("SUCCESS", result.content[0].text)
                with patch("ticket_manager.get_all", return_value={"success": True, "data": [ticket]}):
                    result = await client.call_tool("get_ticket", {})
                    self.assertIn("Demo support ticket", result.content[0].text)
        asyncio.run(run())

if __name__ == "__main__":
    unittest.main()
