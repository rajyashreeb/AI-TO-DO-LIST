"""
AI Engine for the Todo List Application
Provides intelligent task suggestions and analysis
"""

from datetime import datetime, timedelta
import re


class AIEngine:
    def __init__(self):
        self.priority_keywords = {
            "urgent": "High",
            "today": "High", 
            "important": "High",
            "asap": "High",
            "now": "High",
            "immediate": "High",
            "call": "Medium",
            "email": "Medium",
            "meeting": "Medium",
            "reminder": "Medium",
            "buy": "Low",
            "watch": "Low",
            "research": "Low",
            "read": "Low"
        }
        
        # Common task patterns
        self.patterns = {
            "email_pattern": r"\b(email|send.*email|reply.*email)\b",
            "call_pattern": r"\b(call|phone|dial)\b",
            "meeting_pattern": r"\b(meeting|appointment|zoom|teams)\b",
            "shopping_pattern": r"\b(buy|purchase|shop|grocery|amazon)\b",
            "deadline_pattern": r"\b(due|deadline|by\s+\w+|\d{1,2}/\d{1,2}|\d{4}-\d{2}-\d{2})\b"
        }

    def analyze_task(self, task_description):
        """
        Analyze a task and provide insights
        """
        analysis = {
            "suggested_priority": self._suggest_priority(task_description),
            "estimated_duration": self._estimate_duration(task_description),
            "has_deadline": self._detect_deadline(task_description),
            "suggested_time": self._suggest_optimal_time(task_description),
            "related_tasks": [],
            "keywords_found": self._find_keywords(task_description)
        }
        return analysis

    def _suggest_priority(self, task):
        """
        Suggest priority based on keywords in the task
        """
        task_lower = task.lower()
        
        for keyword, priority in self.priority_keywords.items():
            if keyword in task_lower:
                return priority
        
        # Default priority logic
        urgent_indicators = ["urgent", "critical", "emergency", "crucial"]
        medium_indicators = ["should", "might", "could", "eventually"]
        
        if any(indicator in task_lower for indicator in urgent_indicators):
            return "High"
        elif any(indicator in task_lower for indicator in medium_indicators):
            return "Medium"
        else:
            return "Medium"

    def _estimate_duration(self, task):
        """
        Estimate how long a task might take
        """
        task_lower = task.lower()
        
        if any(word in task_lower for word in ["call", "quick", "brief", "short"]):
            return "15 minutes"
        elif any(word in task_lower for word in ["meeting", "lunch", "interview"]):
            return "1 hour"
        elif any(word in task_lower for word in ["project", "report", "presentation"]):
            return "2-4 hours"
        elif any(word in task_lower for word in ["clean", "organize", "整理"]):
            return "30 minutes - 1 hour"
        else:
            return "30 minutes"

    def _detect_deadline(self, task):
        """
        Detect if there's a deadline mentioned in the task
        """
        # Look for dates in various formats
        date_patterns = [
            r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',  # MM/DD/YYYY or MM-DD-YYYY
            r'\b\d{4}-\d{2}-\d{2}\b',              # YYYY-MM-DD
            r'\b(today|tomorrow|tonight|this week|next week|ASAP|urgent)\b',  # Relative dates
        ]
        
        for pattern in date_patterns:
            matches = re.findall(pattern, task, re.IGNORECASE)
            if matches:
                return matches[0]
        
        return None

    def _suggest_optimal_time(self, task):
        """
        Suggest the best time to do a task based on its nature
        """
        task_lower = task.lower()
        
        if any(word in task_lower for word in ["email", "reply", "respond"]):
            return "Morning or early afternoon"
        elif any(word in task_lower for word in ["call", "meeting", "conference"]):
            return "Business hours (9 AM - 5 PM)"
        elif any(word in task_lower for word in ["research", "analyze", "write"]):
            return "When focus is highest (typically morning)"
        elif any(word in task_lower for word in ["buy", "shop", "errand"]):
            return "After work or weekends"
        else:
            return "Any time that fits your schedule"

    def _find_keywords(self, task):
        """
        Find all relevant keywords in the task
        """
        task_lower = task.lower()
        found_keywords = []
        
        for keyword in self.priority_keywords.keys():
            if keyword in task_lower:
                found_keywords.append(keyword)
        
        return found_keywords

    def suggest_similar_tasks(self, existing_tasks, new_task):
        """
        Suggest similar tasks that might be related
        """
        suggestions = []
        new_task_lower = new_task.lower()
        
        for task in existing_tasks:
            if task['completed']:
                continue
                
            task_desc_lower = task['description'].lower()
            # Check for common words that might indicate related tasks
            if any(word in task_desc_lower for word in new_task_lower.split() if len(word) > 3):
                suggestions.append(task['description'])
        
        return suggestions[:3]  # Return top 3 suggestions

    def get_productivity_insights(self, tasks):
        """
        Provide productivity insights based on task completion patterns
        """
        if not tasks:
            return "No tasks to analyze"
        
        completed = [t for t in tasks if t.get('completed', False)]
        pending = [t for t in tasks if not t.get('completed', False)]
        
        insights = {
            "completion_rate": f"{len(completed)}/{len(tasks)} ({len(completed)/len(tasks)*100:.1f}%)" if tasks else "0%",
            "most_common_priority": self._get_most_common_priority(tasks),
            "average_completion_time": self._calculate_avg_completion_time(completed),
            "suggestion": self._get_productivity_suggestion(len(completed), len(pending))
        }
        
        return insights

    def _get_most_common_priority(self, tasks):
        """
        Determine the most common priority among tasks
        """
        if not tasks:
            return "No tasks"
        
        priority_counts = {}
        for task in tasks:
            priority = task.get('priority', 'Medium')
            priority_counts[priority] = priority_counts.get(priority, 0) + 1
        
        return max(priority_counts, key=priority_counts.get)

    def _calculate_avg_completion_time(self, completed_tasks):
        """
        Calculate average time to complete tasks
        """
        if not completed_tasks:
            return "N/A"
        
        total_duration = 0
        for task in completed_tasks:
            if 'created_at' in task and 'completed_at' in task:
                created = datetime.fromisoformat(task['created_at'].replace('Z', '+00:00'))
                completed = datetime.fromisoformat(task['completed_at'].replace('Z', '+00:00'))
                duration = (completed - created).total_seconds() / 3600  # in hours
                total_duration += duration
        
        if total_duration > 0:
            avg_hours = total_duration / len(completed_tasks)
            return f"{avg_hours:.1f} hours"
        else:
            return "N/A"

    def _get_productivity_suggestion(self, completed_count, pending_count):
        """
        Provide a productivity suggestion based on completion rate
        """
        if pending_count == 0:
            return "Great job! All tasks completed."
        elif completed_count == 0:
            return "Try breaking larger tasks into smaller, manageable chunks."
        else:
            completion_rate = completed_count / (completed_count + pending_count)
            if completion_rate >= 0.7:
                return "Excellent progress! Keep up the good work."
            elif completion_rate >= 0.5:
                return "Good progress, but consider focusing on high-priority items."
            else:
                return "Consider prioritizing tasks and setting specific time blocks for completion."


# Example usage
if __name__ == "__main__":
    ai = AIEngine()
    
    # Test the functionality
    test_task = "Urgent email to client about project deadline tomorrow"
    analysis = ai.analyze_task(test_task)
    
    print(f"Task: {test_task}")
    print(f"Suggested Priority: {analysis['suggested_priority']}")
    print(f"Estimated Duration: {analysis['estimated_duration']}")
    print(f"Optimal Time: {analysis['suggested_time']}")
    print(f"Keywords Found: {analysis['keywords_found']}")