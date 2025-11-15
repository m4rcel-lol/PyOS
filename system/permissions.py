from system.user_manager import user_manager
from system.logger import logger


class PermissionManager:
    ADMIN_COMMANDS = [
        "useradd",
        "userdel",
        "usermod",
        "shutdown",
        "reboot"
    ]
    
    @staticmethod
    def require_admin(func):
        def wrapper(*args, **kwargs):
            if not user_manager.is_admin():
                logger.warning(f"Unauthorized admin action attempted by {user_manager.current_user}")
                return False, "Permission denied: Administrator access required"
            return func(*args, **kwargs)
        return wrapper
    
    @staticmethod
    def require_login(func):
        def wrapper(*args, **kwargs):
            if not user_manager.current_user:
                return False, "Please log in first"
            return func(*args, **kwargs)
        return wrapper
    
    @staticmethod
    def is_admin_command(command):
        return command in PermissionManager.ADMIN_COMMANDS
    
    @staticmethod
    def can_execute(command):
        if PermissionManager.is_admin_command(command):
            return user_manager.is_admin()
        return True


permission_manager = PermissionManager()
