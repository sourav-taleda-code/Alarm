import argparse
import json
import os
import time
import datetime
from zoneinfo import ZoneInfo

Db_File = "tasks.json"

def init_db():
    if not os.path.exists(Db_File):
        with open(Db_File, 'w') as f:
            json.dump([], f)

def add_task(task, deadline, time):
    init_db()
    with open(Db_File, 'r') as f:
        tasks = json.load(f)
    
    tasks.append({
        "taskname": task,
        "deadline": deadline,
        "timezone": time,
        "alert_sent": ""
    })
    
    with open(Db_File, 'w') as f:
        json.dump(tasks, f, indent=4)
    
    print("Task added successfully.")

def list_tasks():
    if not os.path.exists(Db_File):
        print("No tasks found.")
        return
    with open(Db_File, 'r') as f:
        tasks = json.load(f)
    
    print("ID    | Time     | Title")
    print("-" * 40)
    for i, t in enumerate(tasks, start=1):
        print(f"{i:<5} | {t['deadline']:<8} | {t['taskname']}")

def run_clock(timezone):
    try:
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print(datetime.datetime.now(ZoneInfo(timezone)).strftime("%H:%M:%S"))
            time.sleep(1)
    except KeyboardInterrupt:
        pass

def main():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("task")
    add_parser.add_argument("deadline")
    # Make timezone optional so it works with the README examples
    add_parser.add_argument("timezone", nargs="?", default="Asia/Kolkata")
    
    clock_parser = subparsers.add_parser("clock")
    clock_parser.add_argument("timezone", nargs="?", default="Asia/Kolkata")
    
    list_parser = subparsers.add_parser("list")
    
    args = parser.parse_args()
    
    if args.command == "add":
        add_task(args.task, args.deadline, args.timezone)
    elif args.command == "clock":
        run_clock(args.timezone)
    elif args.command == "list":
        list_tasks()

if __name__ == "__main__":
    main()
