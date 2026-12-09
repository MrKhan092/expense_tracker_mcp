# Expense Tracker MCP Server

An [MCP](https://modelcontextprotocol.io) server for tracking personal expenses by chatting with an AI assistant such as Claude Desktop. Built with [FastMCP](https://gofastmcp.com) and SQLite.

> **Status:** in development.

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

## Example prompts

- "Add ₹250 for lunch today"
- "Show my expenses for this month"
- "How much did I spend on transport?"
- "Add a category called pets with subcategory food"