import json
import os
from datetime import datetime


class TodoList:
    def __init__(self, filename='tasks.json'):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        """Load tasks from the JSON file"""
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        return []

    def save_tasks(self):
        """Save tasks to the JSON file"""
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=2)

    def add_task(self, description, priority=None):
        """Add a new task to the list"""
        improved_task = self.improve_task(description)
        
        if priority is None:
            priority = self.suggest_priority(description)
        
        task = {
            'id': len(self.tasks) + 1,
            'description': improved_task,
            'priority': priority,
            'completed': False,
            'created_at': datetime.now().isoformat(),
            'due_date': None
        }
        self.tasks.append(task)
        self.save_tasks()
        return task

    def remove_task(self, task_id):
        """Remove a task by ID"""
        self.tasks = [task for task in self.tasks if task['id'] != task_id]
        self.save_tasks()

    def complete_task(self, task_id):
        """Mark a task as completed"""
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = True
                self.save_tasks()
                return True
        return False

    def list_tasks(self, show_completed=True):
        """Return all tasks or filter based on completion status"""
        if show_completed:
            return self.tasks
        return [task for task in self.tasks if not task['completed']]

    def suggest_priority(self, task):
        """Determine priority based on keywords"""
        keywords = {
            "urgent": "High",
            "today": "High",
            "important": "High",
            "call": "Medium",
            "email": "Medium",
            "buy": "Low",
            "watch": "Low"
        }

        task_lower = task.lower()
        for word, priority in keywords.items():
            if word in task_lower:
                return priority
        return "Medium"

    def improve_task(self, task):
        """Format task by capitalizing and adding a period"""
        return task.capitalize().strip() + "."

    def set_due_date(self, task_id, due_date):
        """Set a due date for a task"""
        for task in self.tasks:
            if task['id'] == task_id:
                task['due_date'] = due_date
                self.save_tasks()
                return True
        return False

    def get_tasks_by_priority(self, priority_level):
        """Get all tasks with a specific priority"""
        return [task for task in self.tasks if task['priority'] == priority_level]

    def get_overdue_tasks(self):
        """Get tasks that are overdue"""
        today = datetime.now().date()
        overdue = []
        for task in self.tasks:
            if task['due_date'] and not task['completed']:
                due_date = datetime.fromisoformat(task['due_date']).date()
                if due_date < today:
                    overdue.append(task)
        return overdue


def print_tasks(tasks):
    """Print tasks in a formatted way"""
    if not tasks:
        print("No tasks found.")
        return
    
    for task in tasks:
        status = "✓" if task['completed'] else "○"
        due_date_str = f" (Due: {task['due_date']})" if task['due_date'] else ""
        print(f"{status} [{task['id']}] {task['description']} - Priority: {task['priority']}{due_date_str}")


def main():
    todo = TodoList()
    
    while True:
        print("\n=== AI Todo List Application ===")
        print("1. Add Task")
        print("2. List All Tasks")
        print("3. Mark Task as Completed")
        print("4. Remove Task")
        print("5. View Tasks by Priority")
        print("6. Set Due Date")
        print("7. View Overdue Tasks")
        print("8. Exit")
        
        choice = input("Enter your choice (1-8): ").strip()
        
        if choice == '1':
            description = input("Enter task description: ")
            task = todo.add_task(description)
            print(f"Added task: {task['description']} with priority: {task['priority']}")
            
        elif choice == '2':
            print("\nAll Tasks:")
            print_tasks(todo.list_tasks())
            
        elif choice == '3':
            task_id = int(input("Enter task ID to mark as completed: "))
            if todo.complete_task(task_id):
                print("Task marked as completed!")
            else:
                print("Task not found.")
                
        elif choice == '4':
            task_id = int(input("Enter task ID to remove: "))
            todo.remove_task(task_id)
            print("Task removed!")
            
        elif choice == '5':
            priority = input("Enter priority level (High/Medium/Low): ")
            tasks = todo.get_tasks_by_priority(priority)
            print(f"\nTasks with {priority} priority:")
            print_tasks(tasks)
            
        elif choice == '6':
            task_id = int(input("Enter task ID: "))
            due_date = input("Enter due date (YYYY-MM-DD): ")
            if todo.set_due_date(task_id, due_date):
                print("Due date set!")
            else:
                print("Task not found.")
                
        elif choice == '7':
            overdue = todo.get_overdue_tasks()
            print("\nOverdue Tasks:")
            print_tasks(overdue)
            
        elif choice == '8':
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()