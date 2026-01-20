<<<<<<< HEAD
# AI-Powered Todo List Application

A smart task management application that uses artificial intelligence to suggest priorities, estimate durations, and optimize scheduling for your daily tasks.

## Features

- **Smart Priority Assignment**: Automatically assigns task priorities based on keywords
- **AI Task Analysis**: Provides insights on task duration and optimal timing
- **Task Management**: Add, complete, delete, and organize tasks
- **Statistics & Insights**: Track your productivity with detailed analytics
- **Schedule Optimization**: AI suggests the best time to complete tasks
- **Data Persistence**: Tasks saved locally in JSON format
- **Backup System**: Automatic backup of your task data

## Components

### Core Modules

1. **TodoApp** - Main application controller
2. **Storage Module** - Handles data persistence
3. **AI Engine** - Provides intelligent task analysis
4. **Task Manager** - Manages task operations

### Key Functions

- **Priority Detection**: Identifies urgency based on keywords like "urgent", "today", "important"
- **Task Formatting**: Automatically formats tasks with proper capitalization
- **Productivity Insights**: Analyzes completion patterns to provide suggestions

## Installation & Usage

1. Make sure you have Python installed on your system
2. Navigate to the project directory
3. Run the application with:
   ```
   python todo.py
   ```

## How It Works

The application uses keyword matching to determine task priority:

- **High Priority**: "urgent", "today", "important", "asap", "now", "immediate"
- **Medium Priority**: "call", "email", "meeting", "reminder"
- **Low Priority**: "buy", "watch", "research", "read"

## Menu Options

1. **Add New Task** - Create a new task with AI-assisted priority setting
2. **View All Tasks** - See all your tasks organized by priority
3. **Mark Task as Complete** - Update task completion status
4. **Delete Task** - Remove unwanted tasks
5. **Set Task Priority** - Manually adjust task priority
6. **AI Task Analysis** - Get AI insights for a specific task
7. **View Statistics** - See productivity metrics
8. **Suggest Optimal Schedule** - Get AI-recommended task schedule
9. **Backup Tasks** - Create a backup of your task data
10. **Exit** - Close the application

## Example Usage

When adding a task like "Call client about urgent contract today", the AI engine will:
- Identify keywords: "call", "urgent", "today"
- Suggest High priority
- Estimate duration: 15 minutes
- Recommend optimal time: Business hours (9 AM - 5 PM)

## Data Storage

All tasks are stored in `tasks.json` file in the following format:
```json
[
  {
    "id": 1,
    "description": "Complete project proposal.",
    "priority": "High",
    "completed": false,
    "created_at": "2023-10-15T10:30:00.123456",
    "due_date": null
  }
]
```

## Backup & Recovery

The application automatically creates backups of your task data. To restore from a backup:
1. Locate the backup file (named with timestamp)
2. Use the restore function in the storage module

## Customization

You can modify the priority keywords in the AI engine by updating the `priority_keywords` dictionary in `ai_engine.py`.

## Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Improving the AI algorithms
- Enhancing the user interface

## License

This project is open-source and available under the MIT license.
=======
# AI-TO-DO-LIST
An AI-powered to-do list that helps users organize tasks intelligently. It uses artificial intelligence to prioritize, categorize, and suggest tasks, making productivity simpler and smarter.
 a3461bc7c63a410a1b415dbe00a68c33d26c804a
