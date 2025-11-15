import os
import getpass
from system.config import config_manager
from system.user_manager import user_manager
from system.theming import theme
from system.logger import logger


class SetupWizard:
    def __init__(self):
        self.username = None
        self.password = None
        self.theme_choice = "dark"
        self.layout = "standard"
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def run(self):
        self.clear_screen()
        logger.info("First-time setup wizard started")
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("Welcome to PyOS - First Time Setup")))
        print(theme.primary("=" * 60))
        print()
        print(theme.secondary("Let's configure your new operating system!"))
        print()
        
        input(theme.accent("Press Enter to begin..."))
        
        if self._create_user() and self._choose_theme() and self._choose_layout():
            self._finalize_setup()
            return True
        
        return False
    
    def _create_user(self):
        self.clear_screen()
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("Step 1: Create Your User Account")))
        print(theme.primary("=" * 60))
        print()
        
        while True:
            username = input(theme.secondary("Enter username: ")).strip()
            
            if not username:
                print(theme.error("Username cannot be empty"))
                continue
            
            if len(username) < 3:
                print(theme.error("Username must be at least 3 characters"))
                continue
            
            if not username.isalnum():
                print(theme.error("Username must contain only letters and numbers"))
                continue
            
            self.username = username
            break
        
        print()
        
        while True:
            password = getpass.getpass(theme.secondary("Enter password: "))
            
            if not password:
                print(theme.error("Password cannot be empty"))
                continue
            
            if len(password) < 4:
                print(theme.error("Password must be at least 4 characters"))
                continue
            
            confirm = getpass.getpass(theme.secondary("Confirm password: "))
            
            if password != confirm:
                print(theme.error("Passwords do not match. Please try again."))
                continue
            
            self.password = password
            break
        
        print()
        print(theme.success(f"✓ User account '{self.username}' created successfully!"))
        input(theme.secondary("\nPress Enter to continue..."))
        return True
    
    def _choose_theme(self):
        self.clear_screen()
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("Step 2: Choose Your Theme")))
        print(theme.primary("=" * 60))
        print()
        
        available_themes = theme.get_available_themes()
        
        for i, theme_name in enumerate(available_themes, 1):
            print(theme.secondary(f"  {i}. {theme_name.capitalize()}"))
        
        print()
        
        while True:
            try:
                choice = input(theme.accent(f"Select theme (1-{len(available_themes)}): "))
                choice_idx = int(choice) - 1
                
                if 0 <= choice_idx < len(available_themes):
                    self.theme_choice = available_themes[choice_idx]
                    break
                else:
                    print(theme.error("Invalid choice. Please try again."))
            except ValueError:
                print(theme.error("Please enter a valid number."))
        
        print()
        print(theme.success(f"✓ Theme '{self.theme_choice}' selected!"))
        input(theme.secondary("\nPress Enter to continue..."))
        return True
    
    def _choose_layout(self):
        self.clear_screen()
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("Step 3: Choose Desktop Layout")))
        print(theme.primary("=" * 60))
        print()
        
        layouts = ["standard", "minimal", "classic"]
        
        for i, layout in enumerate(layouts, 1):
            print(theme.secondary(f"  {i}. {layout.capitalize()}"))
        
        print()
        
        while True:
            try:
                choice = input(theme.accent(f"Select layout (1-{len(layouts)}): "))
                choice_idx = int(choice) - 1
                
                if 0 <= choice_idx < len(layouts):
                    self.layout = layouts[choice_idx]
                    break
                else:
                    print(theme.error("Invalid choice. Please try again."))
            except ValueError:
                print(theme.error("Please enter a valid number."))
        
        print()
        print(theme.success(f"✓ Layout '{self.layout}' selected!"))
        input(theme.secondary("\nPress Enter to continue..."))
        return True
    
    def _finalize_setup(self):
        self.clear_screen()
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("Finalizing Setup...")))
        print(theme.primary("=" * 60))
        print()
        
        user_manager.create_user(self.username, self.password, is_admin=True)
        print(theme.success("✓ User account created"))
        
        config_manager.set("theme", self.theme_choice)
        theme.set_theme(self.theme_choice)
        print(theme.success("✓ Theme applied"))
        
        config_manager.set("desktop_layout", self.layout)
        print(theme.success("✓ Desktop layout configured"))
        
        config_manager.complete_setup()
        print(theme.success("✓ Setup completed"))
        
        print()
        print(theme.accent("=" * 60))
        print(theme.bold(theme.success("Welcome to PyOS!")))
        print(theme.accent("=" * 60))
        print()
        
        logger.info(f"First-time setup completed for user: {self.username}")
        
        input(theme.secondary("Press Enter to continue to login..."))
