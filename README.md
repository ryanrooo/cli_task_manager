# Task Manager CLI

A lightweight, professional Command Line Interface (CLI) built with Python for managing your daily tasks. This project uses a modular architecture, persistent JSON storage, and automated unit testing.

## Features

- **Subcommand Interface**: Clean usage pattern similar to `git` or `docker`.
- **Persistent Storage**: All tasks are saved to a local `tasks.json` file.
- **Automatic ID Generation**: Tasks are assigned unique numerical IDs automatically.
- **Status Tracking**: Manage tasks through `todo`, `in_progress`, and `done` states.
- **Automated Testing**: Comprehensive test suite included to ensure reliability.

## Installation

1. Ensure you have **Python 3.6+** installed.
2. Clone this repository or download the files.
3. No external dependencies are required—everything uses Python's standard library!

## Usage Guide

The script follows a `python main.py [command] [options]` pattern.

### 1. Add a Task
Add a new task with an optional status (defaults to `todo`).
```bash
python main.py add "Finish README documentation"
python main.py add "Buy groceries" --status todo
```

### 2. List Tasks
Show all tasks or filter by status.
```bash
python main.py list
python main.py list --status in_progress
```

### 3. Update a Task
Modify the description or status of an existing task using its ID.
```bash
python main.py update 1 --status done
python main.py update 2 --description "New description" --status in_progress
```

### 4. Remove a Task
Permanently delete a task by its ID.
```bash
python main.py remove 1
```

## Running Tests

This project uses the `unittest` framework to verify all core logic. To run the tests:

```bash
python test_main.py
```

## Project Structure

- `main.py`: The primary entry point containing the CLI logic and data handlers.
- `test_main.py`: Unit tests for ensuring the application behaves correctly.
- `tasks.json`: Your local database (automatically created on first run).
- `app.log`: Application logs for debugging and history tracking.

---
*Created as a learning project for Python CLI development and Unit Testing.*

https://roadmap.sh/projects/task-tracker
