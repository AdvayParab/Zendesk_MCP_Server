# Zendesk Ticket Management MCP Server

A Python/FastMCP integration prototype for exposing Zendesk support-ticket operations to MCP-compatible AI agents. Shared validators and a ticket manager separate API request construction from tool response formatting.

## Implemented MCP tools

| Tool | Purpose |
|---|---|
| `create_ticket(employee_id, subject, description, priority="normal")` | Create a ticket; the employee_id argument is the requester's email |
| `update_ticket(ticket_id, status, comment="")` | Update ticket status and optionally add a comment |
| `get_ticket()` | Retrieve tickets through pagination; display up to 100 in the tool response |

Other operations exist in the manager but are not currently exposed or verified as MCP tools.

## Architecture

```mermaid
flowchart LR
    A[MCP client] --> B[FastMCP server]
    B --> C[Tool handlers]
    C --> D[Ticket manager]
    D --> E[Input validation]
    D --> F[Zendesk HTTP client]
    F --> G[Zendesk API]
```

## Setup

Python 3.12 recommended.

```bash
git clone https://github.com/AdvayParab/Zendesk_MCP_Server.git
cd Zendesk_MCP_Server
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell, use `.\.venv\Scripts\Activate.ps1` and `Copy-Item .env.example .env`.

For a live connection, fill in your authorized Zendesk sandbox subdomain, account email and API token in the local .env file. Never commit this file. Start the server using:

```bash
python server.py
```

Connect an MCP client or Inspector via streamable HTTP at `http://127.0.0.1:8000/mcp`.

## Test without credentials

```bash
python -m unittest discover -s tests -v
```

The tests invoke MCP tools via an in-process client, mock Zendesk responses, and verify request construction, validation, update and retrieval behavior. They do not send any requests to Zendesk.

## Scope

This is a local portfolio prototype. Use synthetic demo tickets or an authorized test account, never production ticket data. The server has no MCP client authentication and must not be exposed publicly. Live account behavior and rate limits require separate integration testing.
