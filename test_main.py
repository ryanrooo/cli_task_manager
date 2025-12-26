import unittest
import os
import json
from main import handle_add, handle_remove, handle_list, get_tasks, initialize_storage, TASK_FILE

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        """Run before each test: initialize a fresh test environment."""
        self.test_file = 'test_tasks.json'
        # Patch the TASK_FILE in main to use our test file
        import main
        main.TASK_FILE = self.test_file
        
        # Start with an empty list
        with open(self.test_file, 'w') as f:
            json.dump([], f)

    def tearDown(self):
        """Run after each test: clean up the test file."""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_add_task(self):
        """Test adding a task."""
        # Mocking the args object that argparse normally provides
        class Args:
            description = "Test Task"
            status = "todo"
        
        handle_add(Args())
        
        tasks = get_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]['description'], "Test Task")
        self.assertEqual(tasks[0]['task_id'], 1)

    def test_add_duplicate_task(self):
        """Test that duplicate tasks aren't allowed."""
        class Args:
            description = "Unique Task"
            status = "todo"
        
        handle_add(Args())
        handle_add(Args()) # Try adding again
        
        tasks = get_tasks()
        self.assertEqual(len(tasks), 1)

    def test_remove_task(self):
        """Test removing a task by ID."""
        # First add a task
        class AddArgs:
            description = "To be removed"
            status = "todo"
        handle_add(AddArgs())
        
        # Then remove it
        class RemoveArgs:
            id = 1
        handle_remove(RemoveArgs())
        
        tasks = get_tasks()
        self.assertEqual(len(tasks), 0)

    def test_automatic_id_generation(self):
        """Test that IDs increment correctly."""
        class Args1:
            description = "Task 1"
            status = "todo"
        class Args2:
            description = "Task 2"
            status = "todo"
            
        handle_add(Args1())
        handle_add(Args2())
        
        tasks = get_tasks()
        self.assertEqual(tasks[0]['task_id'], 1)
        self.assertEqual(tasks[1]['task_id'], 2)

if __name__ == '__main__':
    unittest.main()
