# Expense Tracker MCP Server

An [MCP](https://modelcontextprotocol.io) server for tracking personal expenses by chatting with an AI assistant such as Claude Desktop. Built with [FastMCP](https://gofastmcp.com) and SQLite.

> **Status:** in development.

## Roadmap

- [x] SQLite database setup
- [ ] Add an expense
- [ ] List expenses by date range
- [ ] Update and delete expenses
- [ ] Summaries by category
- [ ] Category and subcategory list
- [ ] Monthly budgets
- [ ] Export to CSV

## Tech stack

- Python (managed with [uv](https://docs.astral.sh/uv/))
- FastMCP
- SQLite

## Project structure

```text
expense_tracker_mcp/
├── src/
│   └── expense_tracker_mcp/
│       ├── __init__.py
│       └── server.py      # MCP server
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting started

You need [uv](https://docs.astral.sh/uv/). The MCP Inspector also needs Node.js.

```bash
git clone <your-repo-url> expense_tracker_mcp
cd expense_tracker_mcp
uv sync
```

Test with the MCP Inspector:

```bash
uv run fastmcp dev inspector src/expense_tracker_mcp/server.py
```

Install in Claude Desktop, then restart the app:

```bash
uv run fastmcp install claude-desktop src/expense_tracker_mcp/server.py
```

## Database

The database file `expenses.db` is created automatically next to `server.py`. It is ignored by Git.

| Column      | Type    | Description            |
|-------------|---------|------------------------|
| id          | INTEGER | Primary key            |
| date        | TEXT    | Date as `YYYY-MM-DD`   |
| amount      | REAL    | Amount spent           |
| category    | TEXT    | Main category          |
| subcategory | TEXT    | Optional               |
| note        | TEXT    | Optional               |

## Example prompts (once the tools are built)

- "Add ₹250 for lunch today"
- "Show my expenses for this month"
- "How much did I spend on transport?"