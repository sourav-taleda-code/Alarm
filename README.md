# CLI Task Management & Alarm System

A command-line based task and reminder management tool built in Python. This project allows you to create, view, update, and delete reminders. It also displays the current system time. Tasks are persistently stored locally in a JSON file (`task.json`).

## Features

- **Task Management**: Add and List your reminders.
- **Clock**: Quickly view the current time directly in your terminal (with timezone support).
- **Local Storage**: All data is stored in a clean, human-readable JSON format (`tasks.json`).
- **Background Daemon**: A daemon process (`daemen.py`) that runs in the background and triggers alerts (beeps) when a reminder is due (120, 60, and 30 minutes before the deadline).

## Prerequisites

- **Python 3.x**

## Setup

1. Make sure Python 3 is installed on your system.
2. Navigate to the project directory:
   ```bash
   cd path/to/Assignments
   ```
3. Run the CLI tool using Python.

## Usage

You can use `cli.py` to interact with your reminders. If you are unsure of the commands, you can always run `python cli.py -h` or `python cli.py --help` for assistance.

### 1. Show Current Time

Displays the current time in `HH:MM:SS` format.

```bash
python cli.py clock
```

### 2. Add a Reminder

Create a new reminder with a title and a time.

```bash
python cli.py add "Standup at" 10:30
python cli.py add "Lunch break" 13:00
```

### 3. List Reminders

View all of your current reminders.

```bash
python cli.py list
```

**Example Output:**
```
ID    | Time     | Title
----------------------------------------
1     | 10:30    | Standup at
2     | 13:00    | Lunch break
```

*(Update and Delete commands are planned for future releases).*
## Architecture

This project follows a decoupled, two-part architecture connected by a shared data layer. This design separates the user interface (CLI) from the continuous background processing (Daemon).

```mermaid
graph TD
    User([User])
    CLI[cli.py<br>Command Line Interface]
    Daemon[daemen.py<br>Background Process]
    Storage[(tasks.json<br>Local Data Store)]
    OS[System<br>Terminal Beep \a]

    User -- "Runs Commands<br>(add, list, clock)" --> CLI
    CLI -- "Reads & Writes<br>JSON Data" --> Storage
    Daemon -- "Polls every 10s<br>for due tasks" --> Storage
    Daemon -- "Triggers Alarm at<br>120m, 60m, 30m" --> OS
```

### Components

1. **`cli.py` (The Client)**
   - Acts as the main entry point for user interaction.
   - Built using Python's native `argparse` module to handle command routing (e.g., `add`, `list`, `clock`).
   - Responsibilities: Parsing user input, appending new tasks, and displaying tasks or the current time in the specified timezone.
   - Execution Model: Short-lived. It runs when invoked by the user and terminates immediately after execution.

2. **`tasks.json` (The Shared Data Layer)**
   - Serves as the single source of truth for both the client and the daemon.
   - Format: A lightweight, human-readable JSON array of task objects (containing `taskname`, `deadline`, `timezone`, and `alert_sent`).
   - Advantage: Using a flat JSON file allows for easy debugging and zero-dependency data management.

3. **`daemen.py` (The Background Worker)**
   - A long-running process designed to run quietly in the background.
   - Responsibilities: Continuously polling `tasks.json` every 10 seconds, comparing the current system time in UTC against timezone-aware deadlines, and triggering an alert when a task is 120, 60, or 30 minutes away.
   - Execution Model: Continuous `while True` loop with safe `time.sleep(10)` intervals and error recovery.
