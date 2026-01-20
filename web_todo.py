"""
Web-based Todo List Application
Flask web interface for the AI-powered todo list
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from storage import TaskManager, Storage
from ai_engine import AIEngine
from auth import user_manager, session_manager
from quotes import quote_manager
from progress_tracker import progress_tracker
import json
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your-todo-app-secret-key-change-this-in-production'

# Authentication decorator
def require_login(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        # Validate session
        is_valid, username = session_manager.validate_session(session['user_id'])
        if not is_valid:
            session.clear()
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Initialize components
storage = Storage('tasks.json')
task_manager = TaskManager(storage)
ai_engine = AIEngine()

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not username or not password:
            return render_template('login.html', error='Please enter both username and password')
        
        success, message = user_manager.authenticate_user(username, password)
        if success:
            # Create session
            session_id = session_manager.create_session(username)
            session['user_id'] = session_id
            session['username'] = username
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error=message)
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        email = request.form.get('email', '').strip()
        
        if not username or not password:
            return render_template('register.html', error='Username and password are required')
        
        success, message = user_manager.register_user(username, password, email if email else None)
        if success:
            flash('Registration successful! Please log in.', 'success')
            return redirect(url_for('login'))
        else:
            return render_template('register.html', error=message)
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    """Logout user"""
    if 'user_id' in session:
        session_manager.destroy_session(session['user_id'])
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/')
@require_login
def index():
    """Main dashboard page"""
    tasks = task_manager.get_all_tasks()
    
    # Sort tasks by priority and completion status
    priority_order = {'High': 1, 'Medium': 2, 'Low': 3}
    sorted_tasks = sorted(
        tasks, 
        key=lambda x: (priority_order.get(x.get('priority', 'Medium'), 2), x.get('completed', False))
    )
    
    # Get statistics
    stats = storage.get_statistics()
    insights = ai_engine.get_productivity_insights(tasks)
    
    return render_template('index.html', 
                         tasks=sorted_tasks, 
                         stats=stats, 
                         insights=insights,
                         username=session.get('username', 'User'))

@app.route('/add_task', methods=['POST'])
def add_task():
    """Add a new task"""
    description = request.form.get('description', '').strip()
    priority = request.form.get('priority')
    due_date = request.form.get('due_date')
    reminder_time = request.form.get('reminder_time')
    
    if not description:
        return jsonify({'error': 'Task description cannot be empty'}), 400
    
    # Use AI to suggest priority if not provided
    if not priority:
        priority = ai_engine._suggest_priority(description)
    
    task_data = {
        'description': description + '.',
        'priority': priority,
        'completed': False,
        'due_date': due_date if due_date else None,
        'reminder_time': reminder_time if reminder_time else None
    }
    
    added_task = task_manager.add_task(task_data)
    
    # Get AI analysis for the task
    ai_analysis = ai_engine.analyze_task(description)
    
    return jsonify({
        'success': True,
        'task': added_task,
        'ai_analysis': ai_analysis
    })

@app.route('/complete_task/<int:task_id>')
def complete_task(task_id):
    """Mark a task as complete"""
    task = task_manager.get_task(task_id)
    if task:
        task['completed'] = True
        task['completed_at'] = datetime.now().isoformat()
        task_manager.update_task(task_id, task)
        
        # Track progress if user is logged in
        if 'username' in session:
            # Record completion with current time
            current_hour = datetime.now().hour
            time_category = 'morning' if 5 <= current_hour < 12 else 'evening' if current_hour >= 20 else None
            
            # Get total tasks for today to calculate completion rate
            all_tasks = task_manager.get_all_tasks()
            total_today = len([t for t in all_tasks if not t.get('completed', False)])
            
            new_badges = progress_tracker.record_task_completion(
                session['username'], 
                task_count=1, 
                total_tasks=len(all_tasks),
                time_of_day=time_category
            )
            
            return jsonify({'success': True, 'new_badges': new_badges})
        
        return jsonify({'success': True})
    return jsonify({'error': 'Task not found'}), 404

@app.route('/uncomplete_task/<int:task_id>')
def uncomplete_task(task_id):
    """Mark a task as incomplete"""
    task = task_manager.get_task(task_id)
    if task:
        task['completed'] = False
        task_manager.update_task(task_id, task)
        return jsonify({'success': True})
    return jsonify({'error': 'Task not found'}), 404

@app.route('/delete_task/<int:task_id>')
def delete_task(task_id):
    """Delete a task"""
    task_manager.delete_task(task_id)
    return jsonify({'success': True})

@app.route('/update_priority/<int:task_id>', methods=['POST'])
def update_priority(task_id):
    """Update task priority"""
    priority = request.form.get('priority')
    if priority in ['High', 'Medium', 'Low']:
        task_manager.update_task(task_id, {'priority': priority})
        return jsonify({'success': True})
    return jsonify({'error': 'Invalid priority'}), 400

@app.route('/analyze_task/<int:task_id>')
def analyze_task(task_id):
    """Get AI analysis for a specific task"""
    task = task_manager.get_task(task_id)
    if task:
        analysis = ai_engine.analyze_task(task['description'])
        return jsonify({
            'success': True,
            'analysis': analysis,
            'task': task
        })
    return jsonify({'error': 'Task not found'}), 404

@app.route('/schedule')
def schedule():
    """Get AI-suggested schedule"""
    tasks = task_manager.get_tasks_by_status(completed=False)
    
    # Sort by priority
    priority_order = {'High': 1, 'Medium': 2, 'Low': 3}
    sorted_tasks = sorted(
        tasks,
        key=lambda x: (priority_order.get(x.get('priority', 'Medium'), 2), x['id'])
    )
    
    schedule_items = []
    for task in sorted_tasks:
        ai_analysis = ai_engine.analyze_task(task['description'])
        schedule_items.append({
            'task': task,
            'duration': ai_analysis['estimated_duration'],
            'optimal_time': ai_analysis['suggested_time']
        })
    
    return jsonify({
        'success': True,
        'schedule': schedule_items
    })

@app.route('/statistics')
def statistics():
    """Get detailed statistics"""
    tasks = task_manager.get_all_tasks()
    stats = storage.get_statistics()
    insights = ai_engine.get_productivity_insights(tasks)
    
    return jsonify({
        'success': True,
        'statistics': stats,
        'insights': insights
    })

@app.route('/backup')
def backup():
    """Create backup"""
    backup_file = storage.backup_tasks()
    if backup_file:
        return jsonify({
            'success': True,
            'message': f'Backup created: {os.path.basename(backup_file)}'
        })
    return jsonify({'error': 'Failed to create backup'}), 500

@app.route('/quote')
def get_quote():
    """Get a motivational quote"""
    quote_type = request.args.get('type', 'daily')
    
    if quote_type == 'random':
        quote = quote_manager.get_random_quote()
        return jsonify({'success': True, 'quote': quote})
    else:
        daily_motivation = quote_manager.get_daily_motivation()
        return jsonify({'success': True, 'motivation': daily_motivation})

@app.route('/progress/daily')
@require_login
def get_daily_progress():
    """Get today's progress data"""
    progress = progress_tracker.get_daily_progress(session['username'])
    return jsonify({'success': True, 'progress': progress})

@app.route('/progress/weekly')
@require_login
def get_weekly_progress():
    """Get weekly progress summary"""
    summary = progress_tracker.get_weekly_summary(session['username'])
    return jsonify({'success': True, 'summary': summary})

@app.route('/progress/badges')
@require_login
def get_user_badges():
    """Get user's earned badges"""
    badges = progress_tracker.get_user_badges(session['username'])
    stats = progress_tracker.get_progress_stats(session['username'])
    return jsonify({
        'success': True, 
        'badges': badges,
        'stats': stats
    })

@app.route('/upcoming_tasks')
def upcoming_tasks():
    """Get tasks with upcoming due dates and reminders"""
    from datetime import datetime, timedelta
    
    tasks = task_manager.get_tasks_by_status(completed=False)
    now = datetime.now()
    tomorrow = now + timedelta(days=1)
    
    upcoming = []
    due_today = []
    overdue = []
    
    for task in tasks:
        # Check due dates
        if task.get('due_date'):
            try:
                due_date = datetime.fromisoformat(task['due_date'].replace('Z', '+00:00'))
                if due_date.date() == now.date():
                    due_today.append(task)
                elif due_date.date() == tomorrow.date():
                    upcoming.append(task)
                elif due_date < now:
                    overdue.append(task)
            except ValueError:
                pass
        
        # Check reminders
        if task.get('reminder_time'):
            try:
                reminder_time = datetime.fromisoformat(task['reminder_time'].replace('Z', '+00:00'))
                if now <= reminder_time <= (now + timedelta(minutes=30)):
                    # Reminder within 30 minutes
                    upcoming.append({
                        **task,
                        'is_reminder': True,
                        'reminder_due_soon': True
                    })
            except ValueError:
                pass
    
    return jsonify({
        'success': True,
        'due_today': due_today,
        'upcoming': upcoming,
        'overdue': overdue
    })

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    print("Starting web todo list application...")
    print("Visit http://localhost:5000 in your web browser")
    app.run(debug=True, host='0.0.0.0', port=5000)