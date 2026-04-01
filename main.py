# ...existing code...
import argparse
import json
from pathlib import Path
from typing import List, Dict

TASK_FILE = Path(__file__).with_name("tasks.json")

def load_tasks() -> List[Dict]:
    if not TASK_FILE.exists():
        return []
    return json.loads(TASK_FILE.read_text())

def save_tasks(tasks: List[Dict]):
    TASK_FILE.write_text(json.dumps(tasks, indent=2))

def add_task(title: str):
    tasks = load_tasks()
    task = {"id": len(tasks) + 1, "title": title, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: {task['title']}")

def list_tasks(show_all: bool):
    tasks = load_tasks()
    if not tasks:
        print("No tasks.")
        return
    for t in tasks:
        if not show_all and t["done"]:
            continue
        status = "✓" if t["done"] else " "
        print(f"[{status}] {t['id']}: {t['title']}")

def complete_task(task_id: int):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"Marked task #{task_id} done.")
            return
    print(f"No task with id {task_id}.")

def main():
    parser = argparse.ArgumentParser(description="Simple task manager")
    sub = parser.add_subparsers(dest="cmd")

    p_add = sub.add_parser("add", help="Add a new task")
    p_add.add_argument("title", nargs="+", help="Task title")

    p_list = sub.add_parser("list", help="List tasks")
    p_list.add_argument("--all", action="store_true", help="Show completed tasks too")

    p_done = sub.add_parser("done", help="Mark a task done")
    p_done.add_argument("id", type=int, help="Task id")

    args = parser.parse_args()
    if args.cmd == "add":
        add_task(" ".join(args.title))
    elif args.cmd == "list":
        list_tasks(args.all)
    elif args.cmd == "done":
        complete_task(args.id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
# ...existing code...