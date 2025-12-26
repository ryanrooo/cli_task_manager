import argparse
import logging
import sys
import os
import json
from datetime import datetime

# --- CONFIGURATION & LOGGING ---
TASK_FILE = 'tasks.json'

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler('app.log'), logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

# --- DATA HANDLING ---
def initialize_storage():
    """Ensure the task file exists."""
    if not os.path.exists(TASK_FILE):
        with open(TASK_FILE, 'w') as f:
            json.dump([], f)

def get_tasks():
    """Load tasks from JSON."""
    with open(TASK_FILE, 'r') as f:
        return json.load(f)

def save_tasks(tasks):
    """Save tasks to JSON with nice formatting."""
    with open(TASK_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

# --- CLI SETUP ---
def create_parser():
    """Build the command-line argument parser."""
    parser = argparse.ArgumentParser(description='Task Management CLI')
    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Add Command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('description', type=str, help='Task description')
    add_parser.add_argument('-s', '--status', choices=['todo', 'in_progress', 'done'], default='todo')

    # List Command
    list_parser = subparsers.add_parser('list', help='List all tasks')
    list_parser.add_argument('-s', '--status', choices=['todo', 'in_progress', 'done'], help='Filter by status')

    # Update Command
    update_parser = subparsers.add_parser('update', help='Update an existing task')
    update_parser.add_argument('id', type=int, help='Task ID')
    update_parser.add_argument('-d', '--description', type=str)
    update_parser.add_argument('-s', '--status', choices=['todo', 'in_progress', 'done'])

    # Remove Command
    remove_parser = subparsers.add_parser('remove', help='Remove a task')
    remove_parser.add_argument('id', type=int, help='Task ID')

    return parser

# --- ACTION LOGIC ---
def handle_add(args):
    tasks = get_tasks()
    if args.description in [t['description'] for t in tasks]:
        logger.error(f"Task '{args.description}' already exists.")
        return
    
    new_id = max([t['task_id'] for t in tasks], default=0) + 1
    new_task = {
        'task_id': new_id,
        'description': args.description,
        'status': args.status,
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'updated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    tasks.append(new_task)
    save_tasks(tasks)
    logger.info(f"Task {new_id} added successfully.")

def handle_list(args):
    tasks = get_tasks()
    if args.status:
        tasks = [t for t in tasks if t['status'] == args.status]
    
    if not tasks:
        print("No tasks found.")
        return
        
    for task in tasks:
        print(f"[{task['task_id']}] {task['description']} | Status: {task['status']}")

def handle_update(args):
    tasks = get_tasks()
    for task in tasks:
        if task['task_id'] == args.id:
            if args.description: task['description'] = args.description
            if args.status: task['status'] = args.status
            task['updated_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            save_tasks(tasks)
            logger.info(f"Task {args.id} updated successfully.")
            return
    logger.error(f"Task {args.id} not found.")

def handle_remove(args):
    tasks = get_tasks()
    new_tasks = [t for t in tasks if t['task_id'] != args.id]
    if len(new_tasks) < len(tasks):
        save_tasks(new_tasks)
        logger.info(f"Task {args.id} removed successfully.")
    else:
        logger.error(f"Task {args.id} not found.")

# --- MAIN ENTRY POINT ---
def main():
    initialize_storage()
    parser = create_parser()
    args = parser.parse_args()

    # Dispatch to specific handlers
    if args.command == 'add':
        handle_add(args)
    elif args.command == 'list':
        handle_list(args)
    elif args.command == 'update':
        handle_update(args)
    elif args.command == 'remove':
        handle_remove(args)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
