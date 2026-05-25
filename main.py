import sys
from todo import (
    add_task, complete_task, delete_task,
    get_tasks, clear_done, PRIORITIES
)

# ── Display helpers ───────────────────────────────────────────────────────────

PRIORITY_ICON = {"High": "[!]", "Medium": "[-]", "Low": "[.]"}
DONE_ICON     = {True: "[x]", False: "[ ]"}


def print_header():
    print("\n" + "=" * 52)
    print("   Python To-Do List  |  type 'help' for commands")
    print("=" * 52)


def print_tasks(tasks: list) -> None:
    if not tasks:
        print("\n  No tasks found.\n")
        return

    print()
    print(f"  {'ID':<5} {'St':<4} {'Pri':<5} {'Title':<26} {'Due'}")
    print("  " + "-" * 48)

    for t in tasks:
        done_marker     = DONE_ICON[t["done"]]
        priority_marker = PRIORITY_ICON.get(t["priority"], "[-]")
        due             = t["due_date"] or "—"
        title           = t["title"][:25] + "…" if len(t["title"]) > 25 else t["title"]

        # Strike-through style for done tasks
        if t["done"]:
            title = f"\033[2m{title}\033[0m"

        print(f"  {t['id']:<5} {done_marker:<4} {priority_marker:<5} {title:<26} {due}")

    total   = len(tasks)
    pending = sum(1 for t in tasks if not t["done"])
    print("  " + "-" * 48)
    print(f"  {total} task(s)  ·  {pending} pending  ·  {total - pending} done\n")


def print_help():
    print("""
  Commands
  ────────────────────────────────────────────
  add                  Add a new task
  list                 List all tasks
  list pending         Show only pending tasks
  list done            Show completed tasks
  list high            Show high-priority tasks
  list priority        Sort all tasks by priority
  list due             Sort all tasks by due date
  done  <id>           Mark a task as complete
  delete <id>          Delete a task
  clear done           Remove all completed tasks
  help                 Show this help menu
  quit                 Exit the app
  ────────────────────────────────────────────
""")


# ── Input helpers ─────────────────────────────────────────────────────────────

def prompt(text: str, default: str = "") -> str:
    value = input(f"  {text}").strip()
    return value or default


def prompt_priority() -> str:
    print("  Priority:  [1] High  [2] Medium  [3] Low")
    choice = prompt("Choose (1/2/3, default=2): ", "2")
    return PRIORITIES.get(choice, "Medium")


def prompt_due_date() -> str | None:
    raw = prompt("Due date (YYYY-MM-DD, or press Enter to skip): ")
    if not raw:
        return None
    try:
        from datetime import datetime
        datetime.strptime(raw, "%Y-%m-%d")
        return raw
    except ValueError:
        print("  Invalid date format — skipping due date.")
        return None


# ── Command handlers ──────────────────────────────────────────────────────────

def handle_add():
    title = prompt("Task title: ")
    if not title:
        print("  Title cannot be empty.\n")
        return
    priority = prompt_priority()
    due_date = prompt_due_date()
    task = add_task(title, priority, due_date)
    print(f"\n  Added  →  [{task['id']}] {task['title']}  ({task['priority']} priority)\n")


def handle_list(args: list):
    filter_map = {
        "pending":  ("pending", "id"),
        "done":     ("done",    "id"),
        "high":     ("high",    "id"),
        "medium":   ("medium",  "id"),
        "low":      ("low",     "id"),
        "priority": ("all",     "priority"),
        "due":      ("all",     "due_date"),
    }
    arg       = args[0].lower() if args else ""
    filter_by, sort_by = filter_map.get(arg, ("all", "id"))
    tasks     = get_tasks(filter_by, sort_by)
    print_tasks(tasks)


def handle_done(args: list):
    if not args or not args[0].isdigit():
        print("  Usage: done <id>\n")
        return
    task_id = int(args[0])
    if complete_task(task_id):
        print(f"\n  Task {task_id} marked as done!\n")
    else:
        print(f"\n  Task {task_id} not found.\n")


def handle_delete(args: list):
    if not args or not args[0].isdigit():
        print("  Usage: delete <id>\n")
        return
    task_id = int(args[0])
    confirm = prompt(f"Delete task {task_id}? (y/n): ")
    if confirm.lower() == "y":
        if delete_task(task_id):
            print(f"\n  Task {task_id} deleted.\n")
        else:
            print(f"\n  Task {task_id} not found.\n")
    else:
        print("  Cancelled.\n")


def handle_clear(args: list):
    if args and args[0].lower() == "done":
        confirm = prompt("Remove all completed tasks? (y/n): ")
        if confirm.lower() == "y":
            count = clear_done()
            print(f"\n  Removed {count} completed task(s).\n")
        else:
            print("  Cancelled.\n")
    else:
        print("  Usage: clear done\n")


# ── Main loop ─────────────────────────────────────────────────────────────────

def main():
    print_header()
    print_tasks(get_tasks())

    while True:
        try:
            raw   = input("  > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n  Goodbye!\n")
            sys.exit(0)

        if not raw:
            continue

        parts   = raw.split()
        command = parts[0].lower()
        args    = parts[1:]

        if command in ("quit", "exit", "q"):
            print("\n  Goodbye!\n")
            break
        elif command == "add":
            handle_add()
        elif command == "list":
            handle_list(args)
        elif command == "done":
            handle_done(args)
        elif command == "delete":
            handle_delete(args)
        elif command == "clear":
            handle_clear(args)
        elif command == "help":
            print_help()
        else:
            print(f"\n  Unknown command '{command}'. Type 'help' for options.\n")


if __name__ == "__main__":
    main()
