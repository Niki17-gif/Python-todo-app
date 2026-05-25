# ✅ Python To-Do List CLI

A feature-rich command-line to-do app built with pure Python — no external libraries needed. Add tasks, set priorities, track due dates, and stay organised right from your terminal.

---

## Features

- Add tasks with **priority levels** (High / Medium / Low)
- Set **due dates** for tasks
- Mark tasks as **done**
- **Filter** tasks — pending, completed, or by priority
- **Sort** tasks by priority or due date
- Delete individual tasks or **clear all completed** at once
- Data saved locally to `tasks.json` — persists between sessions
- Zero external dependencies — pure Python standard library

---

## Demo

```
====================================================
   Python To-Do List  |  type 'help' for commands
====================================================

  ID    St   Pri   Title                      Due
  ────────────────────────────────────────────────
  1     [ ]  [!]   Submit project report      2025-06-01
  2     [ ]  [-]   Buy groceries              —
  3     [x]  [.]   Read Python docs           —
  ────────────────────────────────────────────────
  3 task(s)  ·  2 pending  ·  1 done

  > add
  Task title: Review pull requests
  Priority:  [1] High  [2] Medium  [3] Low
  Choose (1/2/3, default=2): 1
  Due date (YYYY-MM-DD, or press Enter to skip): 2025-05-30

  Added  →  [4] Review pull requests  (High priority)

  > list priority
  (tasks sorted by High → Medium → Low)

  > done 2
  Task 2 marked as done!

  > clear done
  Remove all completed tasks? (y/n): y
  Removed 2 completed task(s).
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Niki17/python-todo-app.git
cd python-todo-app
```

### 2. Run the app

```bash
python main.py
```

No installation needed — uses only Python's standard library!

---

## Commands

| Command | Description |
|---|---|
| `add` | Add a new task (prompts for title, priority, due date) |
| `list` | Show all tasks |
| `list pending` | Show only pending tasks |
| `list done` | Show completed tasks |
| `list high` | Show high-priority tasks |
| `list priority` | Sort all tasks by priority |
| `list due` | Sort all tasks by due date |
| `done <id>` | Mark a task as complete |
| `delete <id>` | Delete a task by ID |
| `clear done` | Remove all completed tasks |
| `help` | Show help menu |
| `quit` | Exit the app |

---

## Running Tests

```bash
python -m pytest tests/ -v
```

16 tests covering all core logic — add, complete, delete, filter, sort, and clear.

---

## Project Structure

```
python-todo-app/
├── main.py             # CLI interface & command handling
├── todo.py             # Core logic (add, delete, filter, sort)
├── tasks.json          # Auto-created on first run (not committed)
├── requirements.txt    # No dependencies!
├── .gitignore
├── README.md
└── tests/
    └── test_todo.py    # 16 unit tests
```

---

## Built With

- [Python 3](https://www.python.org/) — standard library only (`json`, `os`, `datetime`)

---

## Author

**Sanju** · [@Niki17](https://github.com/Niki17)

---

## License

MIT License — free to use and modify!
