"""
Demo script to showcase the AI Todo List Application features
"""

from todo import TodoApp
from ai_engine import AIEngine
from storage import Storage, TaskManager
import json


def demo_ai_engine():
    """
    Demonstrate AI Engine capabilities
    """
    print("=== AI Engine Demo ===")
    ai = AIEngine()
    
    # Test different task types
    test_tasks = [
        "Urgent email to client about project deadline tomorrow",
        "Buy groceries for the week",
        "Schedule meeting with team for next Monday",
        "Watch tutorial video on machine learning",
        "Important presentation preparation for quarterly review"
    ]
    
    for task in test_tasks:
        print(f"\nTask: {task}")
        analysis = ai.analyze_task(task)
        print(f"  Priority: {analysis['suggested_priority']}")
        print(f"  Duration: {analysis['estimated_duration']}")
        print(f"  Optimal Time: {analysis['suggested_time']}")
        print(f"  Keywords: {analysis['keywords_found']}")


def demo_storage():
    """
    Demonstrate Storage capabilities
    """
    print("\n=== Storage Demo ===")
    storage = Storage('demo_tasks.json')
    
    # Add some demo tasks
    manager = TaskManager(storage)
    
    demo_tasks = [
        {"description": "Complete project proposal.", "priority": "High"},
        {"description": "Send follow-up emails.", "priority": "Medium"},
        {"description": "Research new technologies.", "priority": "Low"}
    ]
    
    for task_data in demo_tasks:
        task_data['completed'] = False
        manager.add_task(task_data)
    
    # Show statistics
    stats = storage.get_statistics()
    print(f"Total Tasks: {stats['total_tasks']}")
    print(f"Completed: {stats['completed_tasks']}")
    print(f"Pending: {stats['pending_tasks']}")
    print(f"High Priority: {stats['high_priority_tasks']}")
    
    # Clean up demo file
    import os
    if os.path.exists('demo_tasks.json'):
        os.remove('demo_tasks.json')


def demo_full_application():
    """
    Demonstrate full application workflow
    """
    print("\n=== Full Application Demo ===")
    app = TodoApp('demo_app_tasks.json')
    
    # Simulate adding tasks
    print("Adding sample tasks...")
    
    # Add a high priority task
    task1 = {
        'description': 'Urgent client call about contract renewal',
        'priority': 'High',
        'completed': False
    }
    app.task_manager.add_task(task1)
    
    # Add a medium priority task
    task2 = {
        'description': 'Email team about weekly meeting schedule',
        'priority': 'Medium',
        'completed': False
    }
    app.task_manager.add_task(task2)
    
    # Add a low priority task
    task3 = {
        'description': 'Buy office supplies for the team',
        'priority': 'Low',
        'completed': False
    }
    app.task_manager.add_task(task3)
    
    # View all tasks
    print("\nAll Tasks:")
    app.view_tasks()
    
    # View statistics
    print("\nStatistics:")
    app.view_statistics()
    
    # Suggest schedule
    print("\nAI Suggested Schedule:")
    app.suggest_optimal_schedule()
    
    # Clean up demo file
    import os
    if os.path.exists('demo_app_tasks.json'):
        os.remove('demo_app_tasks.json')


def main():
    """
    Run all demos
    """
    print("AI Todo List Application - Feature Demonstration")
    print("=" * 50)
    
    try:
        demo_ai_engine()
        demo_storage()
        demo_full_application()
        
        print("\n=== Demo Complete ===")
        print("All features demonstrated successfully!")
        print("\nTo run the interactive application:")
        print("python todo.py")
        
    except Exception as e:
        print(f"Demo encountered an error: {e}")


if __name__ == "__main__":
    main()