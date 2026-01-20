"""
Inspirational Quotes Module for Todo List Application
Provides motivational quotes to encourage productivity and task completion
"""

import random
from datetime import datetime


class QuoteManager:
    def __init__(self):
        self.quotes = self._initialize_quotes()
    
    def _initialize_quotes(self):
        """Initialize the collection of inspirational quotes"""
        return [
            # Productivity & Motivation
            "The secret of getting ahead is getting started. - Mark Twain",
            "Productivity is never an accident. It is always the result of a commitment to excellence. - Paul J. Meyer",
            "You don't have to see the whole staircase, just take the first step. - Martin Luther King Jr.",
            "The way to get started is to quit talking and begin doing. - Walt Disney",
            "Productivity is being able to do things that you were never able to do before. - Franz Kafka",
            
            # Goal Setting & Achievement
            "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
            "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
            "The only way to do great work is to love what you do. - Steve Jobs",
            "Believe you can and you're halfway there. - Theodore Roosevelt",
            "It does not matter how slowly you go as long as you do not stop. - Confucius",
            
            # Time Management
            "Time is what we want most, but what we use worst. - William Penn",
            "You may delay, but time will not. - Benjamin Franklin",
            "Time is the most valuable thing a man can spend. - Theophrastus",
            "Lost time is never found again. - Benjamin Franklin",
            "Time is money. - Benjamin Franklin",
            
            # Perseverance & Determination
            "Our greatest weakness lies in giving up. The most certain way to succeed is always to try just one more time. - Thomas A. Edison",
            "I have not failed. I've just found 10,000 ways that won't work. - Thomas A. Edison",
            "Fall seven times, stand up eight. - Japanese Proverb",
            "The difference between ordinary and extraordinary is that little extra. - Jimmy Johnson",
            "Hard work beats talent when talent doesn't work hard. - Tim Notke",
            
            # Action & Execution
            "Well done is better than well said. - Benjamin Franklin",
            "Action is the foundational key to all success. - Pablo Picasso",
            "Do what you can, with what you have, where you are. - Theodore Roosevelt",
            "The best time to plant a tree was 20 years ago. The second best time is now. - Chinese Proverb",
            "Don't watch the clock; do what it does. Keep going. - Sam Levenson",
            
            # Focus & Concentration
            "Concentrate all your thoughts upon the work in hand. The sun's rays do not burn until brought to a focus. - Alexander Graham Bell",
            "Focus on being productive instead of busy. - Tim Ferriss",
            "The successful warrior is the average man with laser-like focus. - Bruce Lee",
            "Almost all quality improvement comes via simplification of design, manufacturing, layout, processes, and procedures. - Tom Peters",
            "Distractions destroy goals. - Unknown",
            
            # Small Steps & Progress
            "A journey of a thousand miles begins with a single step. - Lao Tzu",
            "Small deeds done are better than great deeds planned. - Peter Marshall",
            "The miracle isn't that I finished. The miracle is that I had the courage to start. - John Bingham",
            "Progress is impossible without change, and those who cannot change their minds cannot change anything. - George Bernard Shaw",
            "Every accomplishment starts with the decision to try. - John F. Kennedy"
        ]
    
    def get_random_quote(self):
        """Get a random inspirational quote"""
        return random.choice(self.quotes)
    
    def get_quote_of_the_day(self):
        """Get quote based on day of year for consistency"""
        day_of_year = datetime.now().timetuple().tm_yday
        index = day_of_year % len(self.quotes)
        return self.quotes[index]
    
    def get_quotes_by_category(self, category):
        """Get quotes filtered by category"""
        categories = {
            'productivity': [q for q in self.quotes if any(word in q.lower() for word in ['productivity', 'started', 'begin', 'doing'])],
            'motivation': [q for q in self.quotes if any(word in q.lower() for word in ['believe', 'courage', 'success', 'dreams'])],
            'time': [q for q in self.quotes if any(word in q.lower() for word in ['time', 'clock', 'moment', 'seconds'])],
            'perseverance': [q for q in self.quotes if any(word in q.lower() for word in ['never give up', 'try again', 'persist', 'continue'])],
            'action': [q for q in self.quotes if any(word in q.lower() for word in ['action', 'do', 'execute', 'implement'])]
        }
        return categories.get(category, self.quotes)
    
    def get_daily_motivation(self):
        """Get structured daily motivation including quote and tip"""
        quote = self.get_quote_of_the_day()
        tips = [
            "🎯 Start with your most important task first",
            "⚡ Break large tasks into smaller, manageable steps",
            "⏰ Set specific time blocks for focused work",
            "✅ Celebrate small wins along the way",
            "💪 Remember: progress over perfection"
        ]
        daily_tip = random.choice(tips)
        
        return {
            'quote': quote,
            'daily_tip': daily_tip,
            'date': datetime.now().strftime("%B %d, %Y")
        }


# Global instance
quote_manager = QuoteManager()