"""
Main Todo List Application
Integrates storage, AI engine, and provides a complete task management solution
"""

from storage import TaskManager, Storage
from ai_engine import AIEngine
import json
from datetime import datetime


class TodoApp:
    def __init__(self, storage_filename='tasks.json'):
        self.storage = Storage(filename=storage_filename)
        self.task_manager = TaskManager(storage=self.storage)
        self.ai_engine = AIEngine()
        self.tasks = self.task_manager.get_all_tasks()

    def run(self):
        """
        Main application loop
        """
        print("Welcome to the AI-Powered Todo List Application!")
        print("=" * 50)
        
        while True:
            self.display_menu()
            choice = input("\nEnter your choice (1-10): ").strip()
            
            if choice == '1':
                self.add_task_interactive()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.mark_task_complete()
            elif choice == '4':
                self.delete_task_interactive()
            elif choice == '5':
                self.set_task_priority()
            elif choice == '6':
                self.analyze_task_with_ai()
            elif choice == '7':
                self.view_statistics()
            elif choice == '8':
                self.suggest_optimal_schedule()
            elif choice == '9':
                self.backup_tasks()
            elif choice == '10':
                print("Thank you for using the AI Todo List Application!")
                break
            else:
                print("Invalid choice. Please enter a number between 1-10.")

    def display_menu(self):
        """
        Display the main menu
        """
        print("\n--- Main Menu ---")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Mark Task as Complete")
        print("4. Delete Task")
        print("5. Set Task Priority")
        print("6. AI Task Analysis")
        print("7. View Statistics")
        print("8. Suggest Optimal Schedule")
        print("9. Backup Tasks")
        print("10. Exit")

    def add_task_interactive(self):
        """
        Interactive task addition with AI assistance
        """
        description = input("\nEnter task description: ").strip()
        if not description:
            print("Task description cannot be empty.")
            return

        # Use AI to analyze the task
        ai_analysis = self.ai_engine.analyze_task(description)
        suggested_priority = ai_analysis['suggested_priority']
        
        print(f"\nAI Analysis:")
        print(f"- Suggested Priority: {suggested_priority}")
        print(f"- Estimated Duration: {ai_analysis['estimated_duration']}")
        print(f"- Optimal Time: {ai_analysis['suggested_time']}")
        
        # Ask user if they want to accept AI suggestions
        accept_priority = input(f"\nAccept suggested priority '{suggested_priority}'? (y/n): ").lower()
        if accept_priority == 'y':
            priority = suggested_priority
        else:
            priority = input("Enter priority (High/Medium/Low): ").capitalize()
            if priority not in ['High', 'Medium', 'Low']:
                priority = 'Medium'
                print("Invalid priority. Defaulting to Medium.")

        task_data = {
            'description': description + '.',
            'priority': priority,
            'completed': False
        }

        added_task = self.task_manager.add_task(task_data)
        print(f"\nTask added successfully with ID {added_task['id']}!")

    def view_tasks(self):
        """
        Display all tasks with formatting
        """
        tasks = self.task_manager.get_all_tasks()
        
        if not tasks:
            print("\nNo tasks found.")
            return

        print(f"\n--- Your Tasks ({len(tasks)} total) ---")
        
        # Sort tasks by priority and completion status
        priority_order = {'High': 1, 'Medium': 2, 'Low': 3}
        sorted_tasks = sorted(
            tasks, 
            key=lambda x: (priority_order.get(x.get('priority', 'Medium'), 2), x.get('completed', False))
        )
        
        for task in sorted_tasks:
            status = "✓ Completed" if task.get('completed', False) else "○ Pending"
            priority = task.get('priority', 'Medium')
            priority_indicator = "🔴" if priority == 'High' else "🟡" if priority == 'Medium' else "🟢"
            
            print(f"{priority_indicator} [{task['id']}] {task['description']} - {status}")
            print(f"   Priority: {priority}")

    def mark_task_complete(self):
        """
        Mark a task as complete
        """
        self.view_tasks()
        if not self.task_manager.get_all_tasks():
            return

        try:
            task_id = int(input("\nEnter task ID to mark as complete: "))
            task = self.task_manager.get_task(task_id)
            
            if task:
                task['completed'] = True
                task['completed_at'] = datetime.now().isoformat()
                self.task_manager.update_task(task_id, task)
                print(f"Task {task_id} marked as complete!")
            else:
                print("Task not found.")
        except ValueError:
            print("Please enter a valid task ID (number).")

    def delete_task_interactive(self):
        """
        Delete a task interactively
        """
        self.view_tasks()
        if not self.task_manager.get_all_tasks():
            return

        try:
            task_id = int(input("\nEnter task ID to delete: "))
            task = self.task_manager.get_task(task_id)
            
            if task:
                confirm = input(f"Are you sure you want to delete '{task['description']}'? (y/n): ").lower()
                if confirm == 'y':
                    self.task_manager.delete_task(task_id)
                    print(f"Task {task_id} deleted!")
                else:
                    print("Deletion cancelled.")
            else:
                print("Task not found.")
        except ValueError:
            print("Please enter a valid task ID (number).")

    def set_task_priority(self):
        """
        Set or update task priority
        """
        self.view_tasks()
        if not self.task_manager.get_all_tasks():
            return

        try:
            task_id = int(input("\nEnter task ID to update priority: "))
            task = self.task_manager.get_task(task_id)
            
            if task:
                print(f"Current priority for '{task['description']}': {task.get('priority', 'Medium')}")
                new_priority = input("Enter new priority (High/Medium/Low): ").capitalize()
                
                if new_priority in ['High', 'Medium', 'Low']:
                    self.task_manager.update_task(task_id, {'priority': new_priority})
                    print(f"Priority updated to {new_priority}!")
                else:
                    print("Invalid priority. Please enter High, Medium, or Low.")
            else:
                print("Task not found.")
        except ValueError:
            print("Please enter a valid task ID (number).")

    def analyze_task_with_ai(self):
        """
        Analyze a specific task using AI
        """
        self.view_tasks()
        if not self.task_manager.get_all_tasks():
            return

        try:
            task_id = int(input("\nEnter task ID to analyze with AI: "))
            task = self.task_manager.get_task(task_id)
            
            if task:
                analysis = self.ai_engine.analyze_task(task['description'])
                
                print(f"\n--- AI Analysis for Task {task_id} ---")
                print(f"Description: {task['description']}")
                print(f"Current Priority: {task.get('priority', 'Medium')}")
                print(f"Suggested Priority: {analysis['suggested_priority']}")
                print(f"Estimated Duration: {analysis['estimated_duration']}")
                print(f"Optimal Time: {analysis['suggested_time']}")
                print(f"Keywords Found: {', '.join(analysis['keywords_found']) if analysis['keywords_found'] else 'None'}")
                
                # Ask if user wants to update priority based on AI suggestion
                if analysis['suggested_priority'] != task.get('priority', 'Medium'):
                    update = input(f"\nUpdate priority to '{analysis['suggested_priority']}' based on AI suggestion? (y/n): ").lower()
                    if update == 'y':
                        self.task_manager.update_task(task_id, {'priority': analysis['suggested_priority']})
                        print("Priority updated based on AI suggestion!")
            else:
                print("Task not found.")
        except ValueError:
            print("Please enter a valid task ID (number).")

    def view_statistics(self):
        """
        Display application statistics
        """
        stats = self.storage.get_statistics()
        insights = self.ai_engine.get_productivity_insights(self.task_manager.get_all_tasks())
        
        print("\n--- Application Statistics ---")
        print(f"Total Tasks: {stats['total_tasks']}")
        print(f"Completed Tasks: {stats['completed_tasks']}")
        print(f"Pending Tasks: {stats['pending_tasks']}")
        print(f"High Priority Tasks: {stats['high_priority_tasks']}")
        print(f"Medium Priority Tasks: {stats['medium_priority_tasks']}")
        print(f"Low Priority Tasks: {stats['low_priority_tasks']}")
        
        print(f"\n--- Productivity Insights ---")
        print(f"Completion Rate: {insights['completion_rate']}")
        print(f"Most Common Priority: {insights['most_common_priority']}")
        print(f"Suggestion: {insights['suggestion']}")

    def suggest_optimal_schedule(self):
        """
        Suggest an optimal schedule based on tasks
        """
        tasks = self.task_manager.get_tasks_by_status(completed=False)
        
        if not tasks:
            print("\nNo pending tasks to schedule.")
            return

        print("\n--- AI Suggested Schedule ---")
        print("Based on priority and estimated duration:\n")
        
        # Sort by priority and then by ID
        priority_order = {'High': 1, 'Medium': 2, 'Low': 3}
        sorted_tasks = sorted(
            tasks,
            key=lambda x: (priority_order.get(x.get('priority', 'Medium'), 2), x['id'])
        )
        
        for i, task in enumerate(sorted_tasks, 1):
            ai_analysis = self.ai_engine.analyze_task(task['description'])
            print(f"{i}. {task['description']}")
            print(f"   Priority: {task.get('priority', 'Medium')} | Duration: {ai_analysis['estimated_duration']}")
            print(f"   Suggested Time: {ai_analysis['suggested_time']}\n")

    def backup_tasks(self):
        """
        Create a backup of all tasks
        """
        backup_file = self.storage.backup_tasks()
        if backup_file:
            print(f"\nBackup created: {backup_file}")
        else:
            print("\nNo tasks to backup.")

    def export_tasks(self, filename=None):
        """
        Export tasks to a file
        """
        if not filename:
            filename = f"exported_tasks_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        tasks = self.task_manager.get_all_tasks()
        with open(filename, 'w') as f:
            json.dump(tasks, f, indent=2)
        
        print(f"Tasks exported to {filename}")


def main():
    """
    Main function to start the application
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()