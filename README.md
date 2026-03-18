# MCP Expense Tracker Server

A simple **Model Context Protocol (MCP) server** for tracking expenses using **FastMCP** and **SQLite**.

This server allows AI agents or tools to:

* Add expenses
* Edit expenses
* Delete expenses
* List expenses within a date range
* Summarize expenses by category

---

# Project Structure

```
test-mcp-server/
│
├── main.py              # MCP server implementation
├── categories.json      # Expense categories
├── expenses.db          # SQLite database
├── pyproject.toml       # Python dependencies
├── uv.lock              # Dependency lock file
├── README.md
└── .gitignore
```

---

# 1️⃣ Clone the Repository

```
git clone https://github.com/KaustavWayne/test-mcp-server.git
cd test-mcp-server
```

---

# 2️⃣ Create Virtual Environment

```
python -m venv .venv
```

Activate the environment:

### Windows

```
.venv\Scripts\activate
```

### Mac/Linux

```
source .venv/bin/activate
```

---

# 3️⃣ Install Dependencies

Using **uv**:

```
uv sync
```

or using **pip**:

```
pip install fastmcp
```

---

# 4️⃣ Run the MCP Server

```
uv run main.py
```

The server will start at:

```
http://localhost:8000/mcp
```

---

# 5️⃣ Test Using MCP Inspector

Run:

```
fastmcp dev inspector main.py
```

Then open the browser UI and connect to:

```
http://localhost:8000/mcp
```

Transport Type:

```
Streamable HTTP
```

---

# Available MCP Tools

### add_expense

Add a new expense entry.

Example:

```
{
 "date": "2026-03-18",
 "amount": 200,
 "category": "Food",
 "subcategory": "Lunch",
 "note": "Biriyani"
}
```

---

### edit_expense

Edit an existing expense.

---

### delete_expense

Delete an expense by ID.

---

### list_expenses

List expenses between two dates.

Example:

```
{
 "start_date": "2026-03-01",
 "end_date": "2026-03-31"
}
```

---

### summarize

Get expense summary by category.

Example:

```
{
 "start_date": "2026-03-01",
 "end_date": "2026-03-31"
}
```

---

# Categories Resource

The MCP server exposes a resource:

```
expense://categories
```

This returns the contents of `categories.json`.

---

# Git Setup (First Time)

If Git asks for identity:

```
git config user.name "Kaustav Roy Chowdhury"
git config user.email "krc.app7@gmail.com"
```
Or Make it global 

```
git config --global user.name "Kaustav Wayne"
git config --global user.email "krc.app7@gmail.com"
```

---

# Git Workflow

Initialize repository:

```
git init
```

Add files:

```
git add .
```

Create commit:

```
git commit -m "Initial commit: MCP Expense Tracker"
```

Add remote repository:

```
git remote add origin https://github.com/KaustavWayne/test-mcp-server.git
```

Rename branch to main:

```
git branch -M main
```

Push to GitHub:

```
git push -u origin main
```

Connect with horizon & github

Then make a proxy server in system pc or laptop . Follow same process above it to create a mcp server & add it to claude desktop

---

# Example Use Cases

* Personal expense tracking
* AI agent financial assistants
* Budget analysis tools
* MCP learning projects

---

# Tech Stack

* Python
* FastMCP
* SQLite
* Model Context Protocol

---

# Author

Kaustav Roy Chowdhury
GitHub: https://github.com/KaustavWayne
