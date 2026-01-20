"""
Storage module for the Todo List Application
Handles saving and loading tasks to/from JSON file
"""

import json
import os
from datetime import datetime


class Storage:
    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.ensure_file_exists()

    def ensure_file_exists(self):
        """
        Ensure the tasks file exists, create it with empty array if it doesn't
        """
        if not os.path.exists(self.filename):
            with open(self.filename, 'w') as f:
                json.dump([], f)

    def load_tasks(self):
        """
        Load tasks from the JSON file
        """
        try:
            with open(self.filename, 'r') as f:
                tasks = json.load(f)
                # Ensure all tasks have required fields
                for task in tasks:
                    if 'id' not in task:
                        task['id'] = self._generate_id(tasks)
                    if 'completed' not in task:
                        task['completed'] = False
                    if 'priority' not in task:
                        task['priority'] = 'Medium'
                    if 'created_at' not in task:
                        task['created_at'] = datetime.now().isoformat()
                return tasks
        except (json.JSONDecodeError, FileNotFoundError):
            # If there's an error reading the file, return an empty list
            return []

    def save_tasks(self, tasks):
        """
        Save tasks to the JSON file
        """
        with open(self.filename, 'w') as f:
            json.dump(tasks, f, indent=2)

    def _generate_id(self, tasks):
        """
        Generate a unique ID for a new task
        """
        if not tasks:
            return 1
        existing_ids = [task.get('id', 0) for task in tasks]
        return max(existing_ids) + 1 if existing_ids else 1

    def backup_tasks(self):
        """
        Create a backup of the current tasks file
        """
        if os.path.exists(self.filename):
            backup_filename = f"{self.filename}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            with open(self.filename, 'r') as original:
                content = original.read()
            with open(backup_filename, 'w') as backup:
                backup.write(content)
            return backup_filename
        return None

    def restore_from_backup(self, backup_filename):
        """
        Restore tasks from a backup file
        """
        if os.path.exists(backup_filename):
            with open(backup_filename, 'r') as backup:
                content = backup.read()
            with open(self.filename, 'w') as original:
                original.write(content)
            return True
        return False

    def clear_tasks(self):
        """
        Clear all tasks from storage
        """
        self.save_tasks([])

    def get_statistics(self):
        """
        Get statistics about stored tasks
        """
        tasks = self.load_tasks()
        if not tasks:
            return {
                'total_tasks': 0,
                'completed_tasks': 0,
                'pending_tasks': 0,
                'high_priority_tasks': 0,
                'medium_priority_tasks': 0,
                'low_priority_tasks': 0
            }
        
        completed = sum(1 for task in tasks if task.get('completed', False))
        pending = len(tasks) - completed
        
        priority_counts = {'High': 0, 'Medium': 0, 'Low': 0}
        for task in tasks:
            priority = task.get('priority', 'Medium')
            if priority in priority_counts:
                priority_counts[priority] += 1
        
        return {
            'total_tasks': len(tasks),
            'completed_tasks': completed,
            'pending_tasks': pending,
            'high_priority_tasks': priority_counts['High'],
            'medium_priority_tasks': priority_counts['Medium'],
            'low_priority_tasks': priority_counts['Low']
        }


class TaskManager:
    def __init__(self, storage=None):
        self.storage = storage or Storage()
        self.tasks = self.storage.load_tasks()

    def add_task(self, task_data):
        """
        Add a new task to the collection
        """
        if 'id' not in task_data:
            task_data['id'] = self.storage._generate_id(self.tasks)
        if 'created_at' not in task_data:
            task_data['created_at'] = datetime.now().isoformat()
        if 'completed' not in task_data:
            task_data['completed'] = False
        if 'priority' not in task_data:
            task_data['priority'] = 'Medium'
        
        self.tasks.append(task_data)
        self.storage.save_tasks(self.tasks)
        return task_data

    def update_task(self, task_id, updates):
        """
        Update a specific task with new data
        """
        for task in self.tasks:
            if task['id'] == task_id:
                task.update(updates)
                if 'updated_at' not in updates:
                    task['updated_at'] = datetime.now().isoformat()
                self.storage.save_tasks(self.tasks)
                return task
        return None

    def delete_task(self, task_id):
        """
        Remove a task from the collection
        """
        self.tasks = [task for task in self.tasks if task['id'] != task_id]
        self.storage.save_tasks(self.tasks)

    def get_task(self, task_id):
        """
        Get a specific task by ID
        """
        for task in self.tasks:
            if task['id'] == task_id:
                return task
        return None

    def get_all_tasks(self):
        """
        Get all tasks
        """
        return self.tasks.copy()

    def get_tasks_by_status(self, completed=None):
        """
        Get tasks filtered by completion status
        """
        if completed is None:
            return self.tasks.copy()
        return [task for task in self.tasks if task.get('completed', False) == completed]

    def get_tasks_by_priority(self, priority):
        """
        Get tasks filtered by priority
        """
        return [task for task in self.tasks if task.get('priority', 'Medium') == priority]

    def clear_all_tasks(self):
        """
        Remove all tasks
        """
        self.tasks = []
        self.storage.clear_tasks()


# Example usage
if __name__ == "__main__":
    # Initialize storage
    storage = Storage()
    
    # Print initial statistics
    stats = storage.get_statistics()
    print("Initial Statistics:", stats)
    
    # Example of using TaskManager
    manager = TaskManager(storage)
    
    # Add a sample task
    sample_task = {
        'description': 'Complete project proposal.',
        'priority': 'High',
        'completed': False
    }
    
    added_task = manager.add_task(sample_task)
    print(f"Added task: {added_task}")
    
    # Get statistics after adding task
    stats = storage.get_statistics()
    print("Updated Statistics:", stats)