# Expense Tracker MCP Server

An [MCP](https://modelcontextprotocol.io) server for tracking personal expenses by chatting with an AI assistant such as Claude Desktop. Built with [FastMCP](https://gofastmcp.com) and SQLite.

> **Status:** in development. The server is deployed, but data is currently shared and stored on a temporary disk (see [Limitations](#limitations)).

## Tools

| Tool | What it does | Inputs |
|------|--------------|--------|
| `add_expense` | Saves a new expense | `date`, `amount`, `category`, `subcategory` (optional), `note` (optional) |
| `list_expenses` | Lists expenses in a date range | `start_date`, `end_date` |
| `summarize` | Totals by category | `start_date`, `end_date`, `category` (optional) |
| `list_categories` | Shows categories and subcategories | none |
| `add_category` | Adds a category or subcategory | `category`, `subcategory` (optional) |

Dates use `YYYY-MM-DD`, and date ranges include both ends.

**Resource:** `expense://categories` returns the contents of `categories.json`.

## Roadmap

- [x] SQLite database setup
- [x] Add an expense
- [x] List expenses by date range
- [ ] Update and delete expenses
- [x] Summaries by category
- [x] Category and subcategory list
- [x] Deploy as a remote server
- [ ] Permanent database (PostgreSQL, e.g. Supabase or Neon)
- [ ] Login (OAuth) so each user has their own account
- [ ] Per-user data (`user_id` on every expense)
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
│       ├── server.py        # MCP server
│       └── categories.json  # categories and subcategories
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

## Deployment

The server is deployed on [FastMCP Cloud](https://fastmcp.app) from this repository.

| Setting | Value |
|---------|-------|
| Entrypoint | `src/expense_tracker_mcp/server.py:mcp` |
| Server URL | `https://track-exp.fastmcp.app/mcp` |
| Environment variable | `DB_PATH=/tmp/expenses.db` |

The `mcp.run(...)` line at the bottom of `server.py` is only used for local runs. The platform starts the server itself.

To run it over HTTP locally:

```bash
uv run python src/expense_tracker_mcp/server.py
```

The server will be at `http://localhost:8000/mcp` if `server.py` ends with `mcp.run(transport="http", host="127.0.0.1", port=8000)`.

## Connect to Claude

1. Open Claude and go to **Settings → Connectors**.
2. Add a custom connector with the server URL `https://track-exp.fastmcp.app/mcp`.
3. Start a chat and try: "Add ₹250 for food today".

## Database

The database file `expenses.db` is created automatically when the server starts. It is ignored by Git, so your spending data is never pushed.

By default it is created next to `server.py`. Set the `DB_PATH` environment variable to store it somewhere else.

| Column      | Type    | Description            |
|-------------|---------|------------------------|
| id          | INTEGER | Primary key            |
| date        | TEXT    | Date as `YYYY-MM-DD`   |
| amount      | REAL    | Amount spent           |
| category    | TEXT    | Main category          |
| subcategory | TEXT    | Optional               |
| note        | TEXT    | Optional               |

## Example prompts

- "Add ₹250 for lunch today"
- "Show my expenses for this month"
- "How much did I spend on transport?"
- "Add a category called pets with subcategory food"

## Limitations

- **Shared data:** there is no login yet, so everyone who connects to the server uses the same database.
- **Temporary storage:** on the cloud, `expenses.db` is stored on a temporary disk and may be deleted when the server restarts or redeploys.

Both are planned fixes: a PostgreSQL database, OAuth login and a `user_id` on every expense.