import os
import sqlite3
from contextlib import closing
from datetime import date as Date
 
from fastmcp import FastMCP
 
DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")
# CATEGORIES_PATH = os.path.join(os.path.dirname(__file__), "categories.json")
 
mcp = FastMCP("ExpenseTracker")
 
def init_db():
    with closing(sqlite3.connect(DB_PATH)) as c, c:
        c.execute("""
            CREATE TABLE IF NOT EXISTS expenses(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                subcategory TEXT DEFAULT '',
                note TEXT DEFAULT ''
            )
        """)
 
 
init_db()
 
@mcp.tool
def add_expense(
    date: Date,
    amount: float,
    category: str,
    subcategory: str = "",
    note: str = "",
) -> dict:
    """Add a new expense. Date is YYYY-MM-DD, amount is in rupees."""
    if amount <= 0:
        raise ValueError("amount must be greater than 0")
    with closing(sqlite3.connect(DB_PATH)) as c, c:
        cur = c.execute(
            "INSERT INTO expenses(date, amount, category, subcategory, note) "
            "VALUES (?,?,?,?,?)",
            (date.isoformat(), amount, category, subcategory, note),
        )
        return {"status": "ok", "id": cur.lastrowid}
 
 
@mcp.tool
def list_expenses(start_date: Date, end_date: Date) -> list[dict]:
    """List expenses within an inclusive date range (YYYY-MM-DD)."""
    with closing(sqlite3.connect(DB_PATH)) as c:
        c.row_factory = sqlite3.Row
        rows = c.execute(
            """
            SELECT id, date, amount, category, subcategory, note
            FROM expenses
            WHERE date BETWEEN ? AND ?
            ORDER BY date, id
            """,
            (start_date.isoformat(), end_date.isoformat()),
        ).fetchall()
        return [dict(r) for r in rows]
 
