import json
import hashlib
from pathlib import Path
from system.logger import logger


class UserManager:
    def __init__(self):
        self.base_dir = Path(__file__).parent.parent
        self.users_file = self.base_dir / "data" / "users.json"
        self.users = self._load_users()
        self.current_user = None
        self.failed_attempts = 0
    
    def _load_users(self):
        if not self.users_file.exists():
            return {}
        
        try:
            with open(self.users_file, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load users: {e}")
            return {}
    
    def _save_users(self):
        try:
            with open(self.users_file, 'w') as f:
                json.dump(self.users, f, indent=4)
            logger.info("Users database saved successfully")
        except Exception as e:
            logger.error(f"Failed to save users: {e}")
    
    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def has_users(self):
        return len(self.users) > 0
    
    def create_user(self, username, password, is_admin=False):
        if username in self.users:
            logger.warning(f"Attempted to create duplicate user: {username}")
            return False
        
        self.users[username] = {
            "password": self._hash_password(password),
            "is_admin": is_admin,
            "created": str(Path(__file__).stat().st_mtime)
        }
        self._save_users()
        logger.info(f"User created: {username}")
        return True
    
    def delete_user(self, username):
        if username not in self.users:
            return False
        
        del self.users[username]
        self._save_users()
        logger.info(f"User deleted: {username}")
        return True
    
    def authenticate(self, username, password):
        if self.failed_attempts >= 3:
            logger.warning(f"Login locked due to too many failed attempts")
            return False
        
        if username not in self.users:
            self.failed_attempts += 1
            logger.warning(f"Login attempt for non-existent user: {username}")
            return False
        
        if self.users[username]["password"] == self._hash_password(password):
            self.current_user = username
            self.failed_attempts = 0
            logger.info(f"User logged in: {username}")
            return True
        else:
            self.failed_attempts += 1
            logger.warning(f"Failed login attempt for user: {username}")
            return False
    
    def change_password(self, username, old_password, new_password):
        if username not in self.users:
            return False
        
        if self.users[username]["password"] != self._hash_password(old_password):
            return False
        
        self.users[username]["password"] = self._hash_password(new_password)
        self._save_users()
        logger.info(f"Password changed for user: {username}")
        return True
    
    def get_all_users(self):
        return list(self.users.keys())
    
    def is_admin(self, username=None):
        user = username or self.current_user
        if user and user in self.users:
            return self.users[user].get("is_admin", False)
        return False
    
    def reset_lockout(self):
        self.failed_attempts = 0


user_manager = UserManager()
