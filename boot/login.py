import os
import getpass
from system.user_manager import user_manager
from system.theming import theme
from system.logger import logger


class LoginScreen:
    def __init__(self):
        self.max_attempts = 3
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show(self):
        self.clear_screen()
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("PyOS Login")))
        print(theme.primary("=" * 60))
        print()
        
        attempts = 0
        
        while attempts < self.max_attempts:
            username = input(theme.secondary("Username: ")).strip()
            
            if not username:
                print(theme.error("Username cannot be empty"))
                continue
            
            password = getpass.getpass(theme.secondary("Password: "))
            
            if user_manager.authenticate(username, password):
                print()
                print(theme.success(f"✓ Welcome, {username}!"))
                logger.info(f"User logged in: {username}")
                return True
            else:
                attempts += 1
                remaining = self.max_attempts - attempts
                
                if remaining > 0:
                    print(theme.error(f"✗ Invalid credentials. {remaining} attempt(s) remaining."))
                    print()
                else:
                    print()
                    print(theme.error("✗ Too many failed attempts. System locked."))
                    print(theme.error("Please reboot the system to try again."))
                    logger.warning("System locked due to failed login attempts")
                    input(theme.secondary("\nPress Enter to return to boot menu..."))
                    return False
        
        return False
