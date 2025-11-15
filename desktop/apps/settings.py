import os
import getpass
from system.theming import theme
from system.config import config_manager
from system.user_manager import user_manager
from system.logger import logger


class Settings:
    def __init__(self):
        self.running = False
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def run(self):
        self.running = True
        
        while self.running:
            self.display_menu()
            choice = input(theme.accent("\nSelect option: ")).strip()
            self.handle_choice(choice)
    
    def display_menu(self):
        self.clear_screen()
        
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("System Settings")))
        print(theme.primary("=" * 70))
        print()
        print(theme.secondary("1. Change Theme"))
        print(theme.secondary("2. Change Desktop Layout"))
        print(theme.secondary("3. User Management"))
        print(theme.secondary("4. Change Password"))
        print(theme.secondary("5. Boot Animation Speed"))
        print(theme.secondary("6. View System Info"))
        print(theme.secondary("7. View Logs"))
        print(theme.secondary("8. Back to Desktop"))
        print()
        print(theme.primary("=" * 70))
    
    def handle_choice(self, choice):
        if choice == '1':
            self.change_theme()
        elif choice == '2':
            self.change_layout()
        elif choice == '3':
            self.user_management()
        elif choice == '4':
            self.change_password()
        elif choice == '5':
            self.change_boot_speed()
        elif choice == '6':
            self.view_system_info()
        elif choice == '7':
            self.view_logs()
        elif choice == '8':
            self.running = False
        else:
            print(theme.error("Invalid option"))
            input(theme.secondary("Press Enter to continue..."))
    
    def change_theme(self):
        self.clear_screen()
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("Theme Settings")))
        print(theme.primary("=" * 70))
        print()
        
        themes = theme.get_available_themes()
        current = config_manager.get("theme")
        
        for i, t in enumerate(themes, 1):
            marker = " (current)" if t == current else ""
            print(theme.secondary(f"{i}. {t.capitalize()}{marker}"))
        
        print()
        choice = input(theme.accent(f"Select theme (1-{len(themes)}): "))
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(themes):
                new_theme = themes[idx]
                theme.set_theme(new_theme)
                config_manager.set("theme", new_theme)
                print(theme.success(f"Theme changed to '{new_theme}'"))
                logger.info(f"Theme changed to {new_theme}")
            else:
                print(theme.error("Invalid choice"))
        except ValueError:
            print(theme.error("Please enter a valid number"))
        
        input(theme.secondary("\nPress Enter to continue..."))
    
    def change_layout(self):
        self.clear_screen()
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("Desktop Layout Settings")))
        print(theme.primary("=" * 70))
        print()
        
        layouts = ["standard", "minimal", "classic"]
        current = config_manager.get("desktop_layout")
        
        for i, layout in enumerate(layouts, 1):
            marker = " (current)" if layout == current else ""
            print(theme.secondary(f"{i}. {layout.capitalize()}{marker}"))
        
        print()
        choice = input(theme.accent(f"Select layout (1-{len(layouts)}): "))
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(layouts):
                new_layout = layouts[idx]
                config_manager.set("desktop_layout", new_layout)
                print(theme.success(f"Layout changed to '{new_layout}'"))
                logger.info(f"Desktop layout changed to {new_layout}")
            else:
                print(theme.error("Invalid choice"))
        except ValueError:
            print(theme.error("Please enter a valid number"))
        
        input(theme.secondary("\nPress Enter to continue..."))
    
    def user_management(self):
        if not user_manager.is_admin():
            print(theme.error("Administrator privileges required"))
            input(theme.secondary("Press Enter to continue..."))
            return
        
        self.clear_screen()
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("User Management")))
        print(theme.primary("=" * 70))
        print()
        print(theme.secondary("1. List Users"))
        print(theme.secondary("2. Create User"))
        print(theme.secondary("3. Delete User"))
        print(theme.secondary("4. Back"))
        print()
        
        choice = input(theme.accent("Select option: "))
        
        if choice == '1':
            self.list_users()
        elif choice == '2':
            self.create_user()
        elif choice == '3':
            self.delete_user()
    
    def list_users(self):
        print()
        print(theme.accent("Registered Users:"))
        print(theme.primary("-" * 70))
        
        users = user_manager.get_all_users()
        for user in users:
            admin_badge = " [ADMIN]" if user_manager.is_admin(user) else ""
            current = " (logged in)" if user == user_manager.current_user else ""
            print(theme.secondary(f"  - {user}{admin_badge}{current}"))
        
        print(theme.primary("-" * 70))
        input(theme.secondary("\nPress Enter to continue..."))
    
    def create_user(self):
        print()
        username = input(theme.secondary("Enter new username: ")).strip()
        
        if not username:
            print(theme.error("Username cannot be empty"))
            input(theme.secondary("Press Enter to continue..."))
            return
        
        password = getpass.getpass(theme.secondary("Enter password: "))
        
        is_admin = input(theme.secondary("Make admin? (yes/no): ")).lower() == 'yes'
        
        if user_manager.create_user(username, password, is_admin):
            print(theme.success(f"User '{username}' created successfully"))
        else:
            print(theme.error(f"Failed to create user '{username}'"))
        
        input(theme.secondary("\nPress Enter to continue..."))
    
    def delete_user(self):
        print()
        username = input(theme.secondary("Enter username to delete: ")).strip()
        
        if username == user_manager.current_user:
            print(theme.error("Cannot delete currently logged-in user"))
            input(theme.secondary("Press Enter to continue..."))
            return
        
        confirm = input(theme.error(f"Delete user '{username}'? (yes/no): "))
        
        if confirm.lower() == 'yes':
            if user_manager.delete_user(username):
                print(theme.success(f"User '{username}' deleted"))
            else:
                print(theme.error(f"User '{username}' not found"))
        
        input(theme.secondary("\nPress Enter to continue..."))
    
    def change_password(self):
        self.clear_screen()
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("Change Password")))
        print(theme.primary("=" * 70))
        print()
        
        old_password = getpass.getpass(theme.secondary("Enter current password: "))
        new_password = getpass.getpass(theme.secondary("Enter new password: "))
        confirm_password = getpass.getpass(theme.secondary("Confirm new password: "))
        
        if new_password != confirm_password:
            print(theme.error("Passwords do not match"))
            input(theme.secondary("\nPress Enter to continue..."))
            return
        
        if user_manager.change_password(user_manager.current_user, old_password, new_password):
            print(theme.success("Password changed successfully"))
        else:
            print(theme.error("Failed to change password - incorrect current password"))
        
        input(theme.secondary("\nPress Enter to continue..."))
    
    def change_boot_speed(self):
        self.clear_screen()
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("Boot Animation Speed")))
        print(theme.primary("=" * 70))
        print()
        
        current = config_manager.get("boot_animation_speed", 0.05)
        print(theme.secondary(f"Current speed: {current} seconds"))
        print()
        print(theme.secondary("Recommended values: 0.01 (fast) - 0.1 (slow)"))
        print()
        
        try:
            new_speed = float(input(theme.accent("Enter new speed: ")))
            if 0.001 <= new_speed <= 1.0:
                config_manager.set("boot_animation_speed", new_speed)
                print(theme.success(f"Boot speed changed to {new_speed}"))
                logger.info(f"Boot animation speed changed to {new_speed}")
            else:
                print(theme.error("Value out of range (0.001 - 1.0)"))
        except ValueError:
            print(theme.error("Invalid number"))
        
        input(theme.secondary("\nPress Enter to continue..."))
    
    def view_system_info(self):
        import platform
        
        self.clear_screen()
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("System Information")))
        print(theme.primary("=" * 70))
        print()
        print(theme.secondary(f"  OS: PyOS v1.0"))
        print(theme.secondary(f"  Host Platform: {platform.system()} {platform.release()}"))
        print(theme.secondary(f"  Python Version: {platform.python_version()}"))
        print(theme.secondary(f"  Current User: {user_manager.current_user}"))
        print(theme.secondary(f"  Admin: {user_manager.is_admin()}"))
        print(theme.secondary(f"  Theme: {config_manager.get('theme')}"))
        print(theme.secondary(f"  Layout: {config_manager.get('desktop_layout')}"))
        print(theme.secondary(f"  Boot Speed: {config_manager.get('boot_animation_speed')}"))
        print()
        print(theme.primary("=" * 70))
        input(theme.secondary("\nPress Enter to continue..."))
    
    def view_logs(self):
        self.clear_screen()
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("System Logs")))
        print(theme.primary("=" * 70))
        print()
        
        logs = logger.get_recent_logs(30)
        
        if logs:
            for log in logs:
                print(theme.secondary(log.strip()))
        else:
            print(theme.secondary("No logs available"))
        
        print()
        print(theme.primary("=" * 70))
        input(theme.secondary("\nPress Enter to continue..."))
