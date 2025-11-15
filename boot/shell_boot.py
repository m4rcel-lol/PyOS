import os
from system.theming import theme
from system.logger import logger
from desktop.apps.terminal import Terminal


class ShellBoot:
    def __init__(self):
        self.terminal = Terminal()
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def start_shell_mode(self):
        self.clear_screen()
        logger.info("System booted in shell mode")
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("PyOS Shell Mode")))
        print(theme.primary("=" * 60))
        print()
        print(theme.secondary("Minimal environment - Terminal access only"))
        print(theme.secondary("Type 'help' for available commands"))
        print(theme.secondary("Type 'exit' to return to boot menu"))
        print()
        print(theme.primary("=" * 60))
        print()
        
        self.terminal.run(shell_mode=True)
    
    def start_safe_mode(self):
        self.clear_screen()
        logger.info("System booted in safe mode")
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("PyOS Safe Mode")))
        print(theme.primary("=" * 60))
        print()
        print(theme.secondary("Safe mode environment loaded"))
        print(theme.secondary("Limited functionality - Core commands only"))
        print(theme.secondary("Type 'help' for available commands"))
        print(theme.secondary("Type 'exit' to return to boot menu"))
        print()
        print(theme.primary("=" * 60))
        print()
        
        self.terminal.run(safe_mode=True)
    
    def start_recovery(self):
        self.clear_screen()
        logger.info("Recovery mode accessed")
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("PyOS Recovery / Setup")))
        print(theme.primary("=" * 60))
        print()
        print(theme.secondary("Recovery Options:"))
        print(theme.secondary("  1. View System Logs"))
        print(theme.secondary("  2. Reset Configuration"))
        print(theme.secondary("  3. User Management"))
        print(theme.secondary("  4. Return to Boot Menu"))
        print()
        print(theme.primary("=" * 60))
        
        while True:
            choice = input(theme.accent("\nSelect option (1-4): "))
            
            if choice == "1":
                self._view_logs()
            elif choice == "2":
                self._reset_config()
            elif choice == "3":
                self._user_management()
            elif choice == "4":
                break
            else:
                print(theme.error("Invalid option. Please try again."))
    
    def _view_logs(self):
        from system.logger import logger as log
        print()
        print(theme.accent("Recent System Logs:"))
        print(theme.primary("-" * 60))
        
        logs = log.get_recent_logs(20)
        if logs:
            for log_line in logs:
                print(theme.secondary(log_line.strip()))
        else:
            print(theme.secondary("No logs available"))
        
        print(theme.primary("-" * 60))
        input(theme.secondary("\nPress Enter to continue..."))
    
    def _reset_config(self):
        print()
        confirm = input(theme.error("Reset all configuration? This cannot be undone. (yes/no): "))
        if confirm.lower() == "yes":
            from system.config import config_manager
            config_manager.config = {
                "first_time_setup": True,
                "theme": "dark",
                "colors": {},
                "desktop_layout": "standard",
                "boot_animation_speed": 0.05
            }
            config_manager.save_config()
            print(theme.success("Configuration reset successfully"))
            logger.info("System configuration reset")
        else:
            print(theme.secondary("Operation cancelled"))
    
    def _user_management(self):
        from system.user_manager import user_manager
        
        print()
        print(theme.accent("User Management:"))
        print(theme.secondary("  1. List Users"))
        print(theme.secondary("  2. Reset Failed Login Attempts"))
        print(theme.secondary("  3. Back"))
        
        choice = input(theme.accent("\nSelect option: "))
        
        if choice == "1":
            users = user_manager.get_all_users()
            if users:
                print(theme.secondary("\nRegistered users:"))
                for user in users:
                    admin_badge = " [ADMIN]" if user_manager.is_admin(user) else ""
                    print(theme.secondary(f"  - {user}{admin_badge}"))
            else:
                print(theme.secondary("No users registered"))
        elif choice == "2":
            user_manager.reset_lockout()
            print(theme.success("Failed login attempts reset"))
