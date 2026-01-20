"""
Authentication module for the Todo List Application
Handles user registration, login, and session management
"""

import hashlib
import json
import os
from datetime import datetime, timedelta


class UserManager:
    def __init__(self, users_file='users.json'):
        self.users_file = users_file
        self.users = self.load_users()
    
    def load_users(self):
        """Load users from JSON file"""
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return {}
        return {}
    
    def save_users(self):
        """Save users to JSON file"""
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f, indent=2)
    
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, username, password, email=None):
        """Register a new user"""
        if username in self.users:
            return False, "Username already exists"
        
        if len(password) < 6:
            return False, "Password must be at least 6 characters"
        
        user_data = {
            'username': username,
            'password_hash': self.hash_password(password),
            'email': email,
            'created_at': datetime.now().isoformat(),
            'last_login': None,
            'active': True
        }
        
        self.users[username] = user_data
        self.save_users()
        return True, "User registered successfully"
    
    def authenticate_user(self, username, password):
        """Authenticate user credentials"""
        if username not in self.users:
            return False, "User not found"
        
        user = self.users[username]
        if not user.get('active', True):
            return False, "Account is deactivated"
        
        if user['password_hash'] == self.hash_password(password):
            # Update last login
            user['last_login'] = datetime.now().isoformat()
            self.save_users()
            return True, "Login successful"
        
        return False, "Invalid password"
    
    def get_user(self, username):
        """Get user data (without password)"""
        if username in self.users:
            user = self.users[username].copy()
            user.pop('password_hash', None)
            return user
        return None
    
    def update_user(self, username, updates):
        """Update user information"""
        if username in self.users:
            # Prevent password updates through this method
            updates.pop('password_hash', None)
            self.users[username].update(updates)
            self.save_users()
            return True
        return False
    
    def delete_user(self, username):
        """Delete a user"""
        if username in self.users:
            del self.users[username]
            self.save_users()
            return True
        return False


class SessionManager:
    def __init__(self, session_timeout_hours=24):
        self.sessions = {}
        self.session_timeout = timedelta(hours=session_timeout_hours)
    
    def create_session(self, username):
        """Create a new session for user"""
        session_id = hashlib.sha256(f"{username}{datetime.now()}".encode()).hexdigest()
        self.sessions[session_id] = {
            'username': username,
            'created_at': datetime.now(),
            'last_activity': datetime.now()
        }
        return session_id
    
    def validate_session(self, session_id):
        """Validate if session is still active"""
        if session_id not in self.sessions:
            return False, None
        
        session = self.sessions[session_id]
        now = datetime.now()
        
        # Check if session has expired
        if now - session['last_activity'] > self.session_timeout:
            del self.sessions[session_id]
            return False, None
        
        # Update last activity
        session['last_activity'] = now
        return True, session['username']
    
    def destroy_session(self, session_id):
        """Destroy a session"""
        if session_id in self.sessions:
            del self.sessions[session_id]
            return True
        return False
    
    def get_active_sessions(self):
        """Get count of active sessions"""
        now = datetime.now()
        active_sessions = {
            sid: session for sid, session in self.sessions.items()
            if now - session['last_activity'] <= self.session_timeout
        }
        return len(active_sessions)


# Global instances
user_manager = UserManager()
session_manager = SessionManager()