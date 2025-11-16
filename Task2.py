# todo.py
"""
Simple Console To-Do List (persistent)
- Uses a text file 'tasks.txt' to store tasks (one task per line)
- Commands: view, add, remove, complete, clear, help, exit
"""

from pathlib import Path

TASKS_FILE = Path("tasks.txt")


def load_tasks():
    """Load tasks from TASKS_FILE. Returns list of dicts: {'text': str, 'done': bool}"""
    tasks = []
    if not TASKS_FILE.exists():
        return tasks
    with TASKS_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            # format: "1|task text" or "0|task text" where first char indicates done (1) or not (0)
            if line.startswith("1|") or line.startswith("0|"):
                status, text = line.split("|", 1)
                tasks.append({"text": text, "done": status == "1"})
            else:
                # backward compatibility: all lines as not-done
                tasks.append({"text": line, "done": False})
    return tasks


def save_tasks(tasks):
    """Save tasks (list of dicts) to TASKS_FILE"""
    with TASKS_FILE.open("w", encoding="utf-8") as f:
        for t in tasks:
            status = "1" if t.get("done") else "0"
            # store as: status|text
            f.write(f"{status}|{t.get('text','')}\n")


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks in your to-do list.\n")
        return
    print("\nYour Tasks:")
    for i, t in enumerate(tasks, start=1):
        mark = "✔" if t.get("done") else " "
        print(f" {i:2d}. [{mark}] {t.get('text')}")
    print("")


def add_task(tasks, text):
    text = text.strip()
    if not text:
        print("Cannot add an empty task.")
        return
    tasks.append({"text": text, "done": False})
    save_tasks(tasks)
    print(f"Added: {text}")


def remove_task(tasks, index):
    try:
        idx = int(index)
    except ValueError:
        print("Please provide the task number to remove (e.g. remove 2).")
        return
    if idx < 1 or idx > len(tasks):
        print("Task number out of range.")
        return
    removed = tasks.pop(idx - 1)
    save_tasks(tasks)
    print(f"Removed: {removed['text']}")


def complete_task(tasks, index):
    try:
        idx = int(index)
    except ValueError:
        print("Please provide the task number to mark complete (e.g. complete 1).")
        return
    if idx < 1 or idx > len(tasks):
        print("Task number out of range.")
        return
    tasks[idx - 1]["done"] = True
    save_tasks(tasks)
    print(f"Marked complete: {tasks[idx - 1]['text']}")


def clear_tasks(tasks):
    confirm = input("Are you sure you want to clear ALL tasks? (y/N): ").strip().lower()
    if confirm == "y":
        tasks.clear()
        save_tasks(tasks)
        print("All tasks cleared.")
    else:
        print("Clear cancelled.")


def print_help():
    print("""
Commands:
  view                - Show all tasks
  add <task text>     - Add a new task, e.g. add Buy groceries
  remove <task no.>   - Remove a task by its number, e.g. remove 2
  complete <task no.> - Mark a task done, e.g. complete 1
  clear               - Remove all tasks (asks confirmation)
  help                - Show this help message
  exit                - Exit the app
""")


def main():
    tasks = load_tasks()
    print("==== Simple To-Do List ====")
    print("Type 'help' to see commands.\n")

    while True:
        try:
            cmd = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting...")
            break

        if not cmd:
            continue

        parts = cmd.split(" ", 1)
        action = parts[0].lower()

        if action == "view":
            show_tasks(tasks)

        elif action == "add":
            if len(parts) == 1:
                # interactive prompt if no text given
                text = input("Enter task: ").strip()
            else:
                text = parts[1]
            add_task(tasks, text)

        elif action == "remove":
            if len(parts) == 1:
                idx = input("Task number to remove: ").strip()
            else:
                idx = parts[1]
            remove_task(tasks, idx)

        elif action in ("complete", "done", "check"):
            if len(parts) == 1:
                idx = input("Task number to mark complete: ").strip()
            else:
                idx = parts[1]
            complete_task(tasks, idx)

        elif action == "clear":
            clear_tasks(tasks)

        elif action == "help":
            print_help()

        elif action in ("exit", "quit"):
            print("Goodbye!")
            break

        else:
            print("Unknown command. Type 'help' to see available commands.")


if __name__ == "__main__":
    main()
