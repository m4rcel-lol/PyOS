import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from boot.boot_menu import BootMenu
from boot.boot_animation import BootAnimation
from boot.setup_wizard import SetupWizard
from boot.login import LoginScreen
from boot.shell_boot import ShellBoot
from desktop.environment import DesktopEnvironment
from system.config import config_manager
from system.user_manager import user_manager
from system.logger import logger


class PyOS:
    def __init__(self):
        self.boot_menu = BootMenu()
        self.boot_animation = BootAnimation()
        self.setup_wizard = SetupWizard()
        self.login_screen = LoginScreen()
        self.shell_boot = ShellBoot()
        self.desktop = DesktopEnvironment()
        self.running = True
    
    def start(self):
        logger.info("PyOS starting...")
        
        while self.running:
            try:
                boot_choice = self.boot_menu.get_selection()
                
                if boot_choice == 0:
                    self.normal_boot()
                elif boot_choice == 1:
                    self.safe_mode_boot()
                elif boot_choice == 2:
                    self.shell_mode_boot()
                elif boot_choice == 3:
                    self.recovery_boot()
            
            except SystemExit as e:
                if e.code == 100:
                    logger.info("System reboot requested")
                    continue
                elif e.code == 0:
                    logger.info("System shutdown requested")
                    self.shutdown()
                    break
                else:
                    break
            except KeyboardInterrupt:
                print("\n")
                logger.warning("System interrupted by user")
                self.shutdown()
                break
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                print(f"\nCritical error: {e}")
                self.shutdown()
                break
    
    def normal_boot(self):
        logger.info("Normal boot initiated")
        self.boot_animation.animate("normal")
        
        if config_manager.is_first_time():
            logger.info("First time setup required")
            if not self.setup_wizard.run():
                return
        
        if not user_manager.has_users():
            logger.warning("No users found, redirecting to setup")
            if not self.setup_wizard.run():
                return
        
        if self.login_screen.show():
            logger.info(f"User {user_manager.current_user} logged in, starting desktop")
            self.desktop.start()
        
        user_manager.reset_lockout()
    
    def safe_mode_boot(self):
        logger.info("Safe mode boot initiated")
        self.boot_animation.animate("safe")
        self.shell_boot.start_safe_mode()
    
    def shell_mode_boot(self):
        logger.info("Shell mode boot initiated")
        self.boot_animation.animate("shell")
        self.shell_boot.start_shell_mode()
    
    def recovery_boot(self):
        logger.info("Recovery mode accessed")
        self.boot_animation.animate("recovery")
        self.shell_boot.start_recovery()
    
    def shutdown(self):
        logger.info("System shutting down")
        self.boot_animation.shutdown_animation()
        self.running = False


def main():
    try:
        pyos = PyOS()
        pyos.start()
    except Exception as e:
        print(f"Fatal error: {e}")
        logger.critical(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
