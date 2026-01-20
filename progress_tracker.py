"""
Daily Progress Tracker with Badge System
Tracks task completion rates and awards achievement badges
"""

from datetime import datetime, timedelta
import json
import os


class ProgressTracker:
    def __init__(self, progress_file='progress.json'):
        self.progress_file = progress_file
        self.progress_data = self.load_progress()
        self.badges = self._initialize_badges()
    
    def load_progress(self):
        """Load progress data from file"""
        if os.path.exists(self.progress_file):
            try:
                with open(self.progress_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return {}
        return {}
    
    def save_progress(self):
        """Save progress data to file"""
        with open(self.progress_file, 'w') as f:
            json.dump(self.progress_data, f, indent=2)
    
    def _initialize_badges(self):
        """Initialize achievement badges"""
        return {
            'first_task': {
                'name': 'First Steps',
                'description': 'Complete your first task',
                'icon': '🎯',
                'requirement': 1,
                'category': 'milestone'
            },
            'five_tasks': {
                'name': 'Getting Started',
                'description': 'Complete 5 tasks in one day',
                'icon': '⭐',
                'requirement': 5,
                'category': 'daily'
            },
            'ten_tasks': {
                'name': 'Productivity Powerhouse',
                'description': 'Complete 10 tasks in one day',
                'icon': '🚀',
                'requirement': 10,
                'category': 'daily'
            },
            'perfect_day': {
                'name': 'Perfect Day',
                'description': 'Complete all daily tasks (100% completion)',
                'icon': '🏆',
                'requirement': 'perfect',
                'category': 'daily'
            },
            'week_streak': {
                'name': 'Weekly Warrior',
                'description': 'Complete tasks for 7 consecutive days',
                'icon': '🔥',
                'requirement': 7,
                'category': 'streak'
            },
            'month_champion': {
                'name': 'Monthly Champion',
                'description': 'Complete tasks for 30 consecutive days',
                'icon': '👑',
                'requirement': 30,
                'category': 'streak'
            },
            'early_bird': {
                'name': 'Early Bird',
                'description': 'Complete 3 tasks before 9 AM',
                'icon': '🌅',
                'requirement': 'morning',
                'category': 'timing'
            },
            'night_owl': {
                'name': 'Night Owl',
                'description': 'Complete tasks after 8 PM',
                'icon': '🌙',
                'requirement': 'evening',
                'category': 'timing'
            }
        }
    
    def record_task_completion(self, username, task_count=1, total_tasks=None, time_of_day=None):
        """Record completed tasks for a user"""
        today = datetime.now().strftime('%Y-%m-%d')
        
        if username not in self.progress_data:
            self.progress_data[username] = {}
        
        if today not in self.progress_data[username]:
            self.progress_data[username][today] = {
                'completed_tasks': 0,
                'total_tasks': 0,
                'badges_earned': [],
                'completion_rate': 0
            }
        
        # Update task counts
        self.progress_data[username][today]['completed_tasks'] += task_count
        if total_tasks:
            self.progress_data[username][today]['total_tasks'] = total_tasks
        
        # Calculate completion rate
        daily_data = self.progress_data[username][today]
        if daily_data['total_tasks'] > 0:
            daily_data['completion_rate'] = round(
                (daily_data['completed_tasks'] / daily_data['total_tasks']) * 100, 1
            )
        
        # Check for new badges
        new_badges = self._check_for_badges(username, today, time_of_day)
        daily_data['badges_earned'].extend(new_badges)
        
        self.save_progress()
        return new_badges
    
    def _check_for_badges(self, username, date, time_of_day=None):
        """Check if user qualifies for any new badges"""
        new_badges = []
        daily_data = self.progress_data[username][date]
        completed_count = daily_data['completed_tasks']
        
        # Check milestone badges
        if completed_count >= 1 and 'first_task' not in self._get_user_badges(username):
            new_badges.append('first_task')
        
        if completed_count >= 5 and 'five_tasks' not in self._get_user_badges(username):
            new_badges.append('five_tasks')
        
        if completed_count >= 10 and 'ten_tasks' not in self._get_user_badges(username):
            new_badges.append('ten_tasks')
        
        # Check perfect day badge
        if (daily_data['total_tasks'] > 0 and 
            daily_data['completion_rate'] == 100 and 
            'perfect_day' not in self._get_user_badges(username)):
            new_badges.append('perfect_day')
        
        # Check timing badges
        current_hour = datetime.now().hour
        if time_of_day == 'morning' or (current_hour >= 5 and current_hour < 9):
            user_badges = self._get_user_badges(username)
            if 'early_bird' not in user_badges:
                # Check if user has completed 3 morning tasks
                morning_tasks = self._count_morning_tasks(username)
                if morning_tasks >= 3:
                    new_badges.append('early_bird')
        
        if time_of_day == 'evening' or current_hour >= 20:
            user_badges = self._get_user_badges(username)
            if 'night_owl' not in user_badges:
                new_badges.append('night_owl')
        
        # Check streak badges
        streak = self._calculate_streak(username)
        if streak >= 7 and 'week_streak' not in self._get_user_badges(username):
            new_badges.append('week_streak')
        if streak >= 30 and 'month_champion' not in self._get_user_badges(username):
            new_badges.append('month_champion')
        
        return new_badges
    
    def _get_user_badges(self, username):
        """Get all badges earned by user"""
        user_badges = []
        if username in self.progress_data:
            for date_data in self.progress_data[username].values():
                user_badges.extend(date_data.get('badges_earned', []))
        return list(set(user_badges))  # Remove duplicates
    
    def _count_morning_tasks(self, username):
        """Count tasks completed in morning hours"""
        morning_count = 0
        if username in self.progress_data:
            for date, date_data in self.progress_data[username].items():
                # We'll assume morning tasks are tracked separately in future versions
                # For now, we'll just check if any tasks were completed
                if date_data['completed_tasks'] > 0:
                    morning_count += 1
        return morning_count
    
    def _calculate_streak(self, username):
        """Calculate current consecutive days streak"""
        if username not in self.progress_data:
            return 0
        
        dates = sorted([datetime.strptime(date, '%Y-%m-%d') 
                       for date in self.progress_data[username].keys()])
        
        if not dates:
            return 0
        
        streak = 1
        current_date = dates[-1]
        
        # Count backwards from most recent date
        for i in range(len(dates) - 2, -1, -1):
            prev_date = dates[i]
            if (current_date - prev_date).days == 1:
                streak += 1
                current_date = prev_date
            else:
                break
        
        return streak
    
    def get_daily_progress(self, username):
        """Get today's progress for a user"""
        today = datetime.now().strftime('%Y-%m-%d')
        
        if (username in self.progress_data and 
            today in self.progress_data[username]):
            return self.progress_data[username][today]
        else:
            return {
                'completed_tasks': 0,
                'total_tasks': 0,
                'badges_earned': [],
                'completion_rate': 0
            }
    
    def get_weekly_summary(self, username, days=7):
        """Get progress summary for the last N days"""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days-1)
        
        summary = {
            'total_completed': 0,
            'total_possible': 0,
            'completion_rate': 0,
            'best_day': 0,
            'current_streak': self._calculate_streak(username),
            'badges_this_week': []
        }
        
        if username not in self.progress_data:
            return summary
        
        current_date = start_date
        while current_date <= end_date:
            date_str = current_date.strftime('%Y-%m-%d')
            if date_str in self.progress_data[username]:
                day_data = self.progress_data[username][date_str]
                summary['total_completed'] += day_data['completed_tasks']
                summary['total_possible'] += day_data['total_tasks']
                summary['badges_this_week'].extend(day_data['badges_earned'])
                if day_data['completed_tasks'] > summary['best_day']:
                    summary['best_day'] = day_data['completed_tasks']
            
            current_date += timedelta(days=1)
        
        if summary['total_possible'] > 0:
            summary['completion_rate'] = round(
                (summary['total_completed'] / summary['total_possible']) * 100, 1
            )
        
        summary['badges_this_week'] = list(set(summary['badges_this_week']))
        return summary
    
    def get_user_badges(self, username):
        """Get detailed badge information for user"""
        earned_badge_keys = self._get_user_badges(username)
        earned_badges = []
        
        for badge_key in earned_badge_keys:
            if badge_key in self.badges:
                badge_info = self.badges[badge_key].copy()
                badge_info['key'] = badge_key
                earned_badges.append(badge_info)
        
        return earned_badges
    
    def get_progress_stats(self, username):
        """Get comprehensive progress statistics"""
        stats = {
            'total_days_active': 0,
            'total_tasks_completed': 0,
            'overall_completion_rate': 0,
            'current_streak': self._calculate_streak(username),
            'total_badges': len(self._get_user_badges(username)),
            'badges_by_category': {}
        }
        
        if username not in self.progress_data:
            return stats
        
        # Calculate totals
        total_completed = 0
        total_possible = 0
        
        for date_data in self.progress_data[username].values():
            stats['total_days_active'] += 1
            total_completed += date_data['completed_tasks']
            total_possible += date_data['total_tasks']
            
            # Categorize badges
            for badge_key in date_data['badges_earned']:
                if badge_key in self.badges:
                    category = self.badges[badge_key]['category']
                    if category not in stats['badges_by_category']:
                        stats['badges_by_category'][category] = 0
                    stats['badges_by_category'][category] += 1
        
        stats['total_tasks_completed'] = total_completed
        
        if total_possible > 0:
            stats['overall_completion_rate'] = round((total_completed / total_possible) * 100, 1)
        
        return stats


# Global instance
progress_tracker = ProgressTracker()