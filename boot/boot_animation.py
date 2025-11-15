import time
import os
from system.theming import theme
from system.config import config_manager


class BootAnimation:
    def __init__(self):
        self.speed = config_manager.get("boot_animation_speed", 0.05)
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def animate(self, boot_mode="normal"):
        self.clear_screen()
        
        logo = [
            "  ____        ___  ____  ",
            r" |  _ \ _   _/ _ \/ ___| ",
            r" | |_) | | | | | \___ \ ",
            " |  __/| |_| | |_| |__) |",
            r" |_|    \__, |\___/____/ ",
            "        |___/            "
        ]
        
        print()
        for line in logo:
            print(theme.primary(line))
            time.sleep(self.speed)
        
        print()
        print(theme.accent(f"  Booting in {boot_mode.upper()} mode..."))
        print()
        
        stages = [
            "Initializing kernel",
            "Loading system modules",
            "Mounting filesystems",
            "Starting system services",
            "Loading user environment",
            "Preparing desktop"
        ]
        
        for stage in stages:
            self._show_progress(stage)
            time.sleep(self.speed * 10)
        
        print()
        print(theme.success("  ✓ Boot complete!"))
        time.sleep(0.5)
    
    def _show_progress(self, task):
        bar_length = 30
        print(theme.secondary(f"  [{task}]"), end=" ")
        
        for i in range(bar_length + 1):
            percent = int((i / bar_length) * 100)
            filled = "█" * i
            empty = "░" * (bar_length - i)
            
            print(f"\r  {theme.secondary(task)}: {theme.primary(filled)}{empty} {percent}%", end="", flush=True)
            time.sleep(self.speed)
        
        print(theme.success(" ✓"))
    
    def shutdown_animation(self):
        self.clear_screen()
        print()
        print(theme.primary("  ____        ___  ____  "))
        print(theme.primary(r" |  _ \ _   _/ _ \/ ___| "))
        print(theme.primary(r" | |_) | | | | | \___ \ "))
        print(theme.primary(" |  __/| |_| | |_| |__) |"))
        print(theme.primary(r" |_|    \__, |\___/____/ "))
        print(theme.primary("        |___/            "))
        print()
        print(theme.accent("  Shutting down..."))
        print()
        
        tasks = [
            "Saving user data",
            "Stopping services",
            "Unmounting filesystems",
            "Powering off"
        ]
        
        for task in tasks:
            print(theme.secondary(f"  {task}..."))
            time.sleep(self.speed * 8)
        
        print()
        print(theme.success("  Goodbye!"))
        time.sleep(1)
        self.clear_screen()
