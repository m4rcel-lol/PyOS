import json
import os
from pathlib import Path


class ConfigManager:
    def __init__(self):
        self.base_dir = Path(__file__).parent.parent
        self.data_dir = self.base_dir / "data"
        self.config_file = self.data_dir / "config.json"
        self.users_file = self.data_dir / "users.json"
        self.logs_dir = self.data_dir / "logs"
        
        self._ensure_directories()
        self._load_or_create_config()
    
    def _ensure_directories(self):
        self.data_dir.mkdir(exist_ok=True)
        self.logs_dir.mkdir(exist_ok=True)
    
    def _load_or_create_config(self):
        if not self.config_file.exists():
            self.config = {
                "first_time_setup": True,
                "theme": "dark",
                "colors": {
                    "primary": "cyan",
                    "secondary": "white",
                    "accent": "yellow",
                    "background": "black",
                    "error": "red",
                    "success": "green"
                },
                "desktop_layout": "standard",
                "boot_animation_speed": 0.05,
                "lockout_attempts": 3
            }
            self.save_config()
        else:
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
    
    def save_config(self):
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=4)
    
    def get(self, key, default=None):
        return self.config.get(key, default)
    
    def set(self, key, value):
        self.config[key] = value
        self.save_config()
    
    def is_first_time(self):
        return self.config.get("first_time_setup", True)
    
    def complete_setup(self):
        self.set("first_time_setup", False)


config_manager = ConfigManager()
