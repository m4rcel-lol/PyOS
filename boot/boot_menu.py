import os
import sys
from system.theming import theme


class BootMenu:
    def __init__(self):
        self.options = [
            "Normal Boot",
            "Safe Mode",
            "Shell Mode",
            "Recovery / Setup"
        ]
        self.selected = 0
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display(self):
        self.clear_screen()
        
        print(theme.primary("=" * 60))
        print(theme.bold(theme.accent("                    PyOS Boot Manager")))
        print(theme.primary("=" * 60))
        print()
        
        for i, option in enumerate(self.options):
            if i == self.selected:
                print(theme.accent(f"  ► {option}"))
            else:
                print(theme.secondary(f"    {option}"))
        
        print()
        print(theme.primary("=" * 60))
        print(theme.secondary("Use ↑/↓ arrows or W/S to navigate, Enter to select"))
        print(theme.primary("=" * 60))
    
    def get_selection(self):
        try:
            if os.name == 'nt':
                import msvcrt
                while True:
                    self.display()
                    key = msvcrt.getch()
                    
                    if key == b'\xe0':
                        key = msvcrt.getch()
                        if key == b'H':
                            self.selected = (self.selected - 1) % len(self.options)
                        elif key == b'P':
                            self.selected = (self.selected + 1) % len(self.options)
                    elif key == b'\r':
                        return self.selected
                    elif key.lower() == b'w':
                        self.selected = (self.selected - 1) % len(self.options)
                    elif key.lower() == b's':
                        self.selected = (self.selected + 1) % len(self.options)
            else:
                import tty
                import termios
                
                fd = sys.stdin.fileno()
                old_settings = termios.tcgetattr(fd)
                
                try:
                    tty.setraw(fd)
                    while True:
                        self.display()
                        ch = sys.stdin.read(1)
                        
                        if ch == '\x1b':
                            ch = sys.stdin.read(2)
                            if ch == '[A':
                                self.selected = (self.selected - 1) % len(self.options)
                            elif ch == '[B':
                                self.selected = (self.selected + 1) % len(self.options)
                        elif ch == '\r' or ch == '\n':
                            return self.selected
                        elif ch.lower() == 'w':
                            self.selected = (self.selected - 1) % len(self.options)
                        elif ch.lower() == 's':
                            self.selected = (self.selected + 1) % len(self.options)
                finally:
                    termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        except (ImportError, Exception):
            self.display()
            while True:
                try:
                    choice = input(theme.accent("\nEnter option number (0-3): "))
                    choice_num = int(choice)
                    if 0 <= choice_num < len(self.options):
                        return choice_num
                    else:
                        print(theme.error("Invalid choice. Please try again."))
                except ValueError:
                    print(theme.error("Please enter a valid number."))
