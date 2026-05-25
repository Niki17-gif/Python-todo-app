import json
import os
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), "tasks.json")

PRIORITIES = {"1": "High", "2": "Medium", "3": "Low"}
PRIORITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}


# ── Storage ──────────────────────────────────────────────────────────────────

def load_tasks() -> list:
    """Load tasks from JSON file. Returns empty list if file missing."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks: list) -> None:
    """Persist tasks list to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


# ── Task operations ───────────────────────────────────────────────────────────

def add_task(title: str, priority: str = "Medium", due_date: str = None) -> dict:
    """Create and save a new task. Returns the created task."""
    tasks = load_tasks()
    task = {
        "id": (max((t["id"] for t in tasks), default=0)) + 1,
        "title": title.strip(),
        "priority": priority,
        "due_date": due_date,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    return task


def complete_task(task_id: int) -> bool:
    """Mark a task as done. Returns True if found and updated."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            return True
    return False


def delete_task(task_id: int) -> bool:
    """Delete a task by ID. Returns True if found and deleted."""
    tasks = load_tasks()
    original_len = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    if len(tasks) == original_len:
        return False
    save_tasks(tasks)
    return True


def get_tasks(filter_by: str = "all", sort_by: str = "id") -> list:
    """
    Return tasks filtered and sorted.
    filter_by: 'all' | 'pending' | 'done' | 'high' | 'medium' | 'low'
    sort_by:   'id'  | 'priority' | 'due_date'
    """
    tasks = load_tasks()

    if filter_by == "pending":
        tasks = [t for t in tasks if not t["done"]]
    elif filter_by == "done":
        tasks = [t for t in tasks if t["done"]]
    elif filter_by in ("high", "medium", "low"):
        tasks = [t for t in tasks if t["priority"].lower() == filter_by]

    if sort_by == "priority":
        tasks.sort(key=lambda t: PRIORITY_ORDER.get(t["priority"], 9))
    elif sort_by == "due_date":
        tasks.sort(key=lambda t: t["due_date"] or "9999-99-99")
    else:
        tasks.sort(key=lambda t: t["id"])

    return tasks


def clear_done() -> int:
    """Remove all completed tasks. Returns count of removed tasks."""
    tasks = load_tasks()
    remaining = [t for t in tasks if not t["done"]]
    removed = len(tasks) - len(remaining)
    save_tasks(remaining)
    return removed
