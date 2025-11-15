import os
import datetime
from system.theming import theme
from system.user_manager import user_manager
from system.config import config_manager
from desktop.apps.file_manager import FileManager
from desktop.apps.settings import Settings
from desktop.apps.terminal import Terminal
from desktop.apps.text_editor import TextEditor
from desktop.apps.about import About


class DesktopEnvironment:
    def __init__(self):
        self.running = False
        self.apps = {
            "file_manager": FileManager(),
            "settings": Settings(),
            "terminal": Terminal(),
            "text_editor": TextEditor(),
            "about": About()
        }
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def start(self):
        self.running = True
        
        while self.running:
            self.display_desktop()
            choice = input(theme.accent("\nSelect application: ")).strip()
            self.handle_choice(choice)
    
    def display_desktop(self):
        self.clear_screen()
        
        layout = config_manager.get("desktop_layout", "standard")
        
        if layout == "standard":
            self._display_standard()
        elif layout == "minimal":
            self._display_minimal()
        elif layout == "classic":
            self._display_classic()
    
    def _display_standard(self):
        print(theme.primary("╔" + "═" * 68 + "╗"))
        print(theme.primary("║") + theme.bold(theme.accent(" " * 28 + "PyOS Desktop" + " " * 28)) + theme.primary("║"))
        print(theme.primary("╚" + "═" * 68 + "╝"))
        print()
        
        self._display_status_bar()
        
        print()
        print(theme.primary("┌" + "─" * 68 + "┐"))
        print(theme.primary("│") + theme.secondary(" " * 25 + "Applications" + " " * 31) + theme.primary("│"))
        print(theme.primary("├" + "─" * 68 + "┤"))
        
        apps = [
            ("1", "📁 File Manager", "Browse and manage files"),
            ("2", "⚙️  Settings", "Configure system settings"),
            ("3", "💻 Terminal", "Command line interface"),
            ("4", "📝 Text Editor", "Create and edit text files"),
            ("5", "ℹ️  About", "About PyOS"),
            ("6", "🚪 Logout", "Return to login screen")
        ]
        
        for num, name, desc in apps:
            print(theme.primary("│ ") + theme.accent(f"{num}.") + theme.secondary(f" {name:<20}") + 
                  theme.primary(f"{desc:>42}") + theme.primary(" │"))
        
        print(theme.primary("└" + "─" * 68 + "┘"))
    
    def _display_minimal(self):
        print(theme.accent("PyOS Desktop") + theme.secondary(" | ") + self._get_time())
        print(theme.primary("-" * 70))
        print()
        
        print(theme.secondary("1. File Manager  2. Settings  3. Terminal"))
        print(theme.secondary("4. Text Editor   5. About     6. Logout"))
        print()
        print(theme.primary("-" * 70))
    
    def _display_classic(self):
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("                         PyOS Desktop")))
        print(theme.primary("=" * 70))
        print()
        
        self._display_status_bar()
        
        print()
        print(theme.accent("Applications:"))
        print()
        print(theme.secondary("  1. File Manager      - Browse and manage files"))
        print(theme.secondary("  2. Settings          - Configure system settings"))
        print(theme.secondary("  3. Terminal          - Command line interface"))
        print(theme.secondary("  4. Text Editor       - Create and edit text files"))
        print(theme.secondary("  5. About             - About PyOS"))
        print(theme.secondary("  6. Logout            - Return to login screen"))
        print()
        print(theme.primary("=" * 70))
    
    def _display_status_bar(self):
        user = user_manager.current_user or "guest"
        admin = " [Admin]" if user_manager.is_admin() else ""
        current_theme = config_manager.get("theme", "dark")
        time_str = self._get_time()
        
        print()
        print(theme.primary("┌" + "─" * 68 + "┐"))
        status_line = f"│ User: {user}{admin} | Theme: {current_theme} | Time: {time_str}"
        padding = 69 - len(status_line)
        print(theme.secondary(status_line + " " * padding) + theme.primary("│"))
        print(theme.primary("└" + "─" * 68 + "┘"))
    
    def _get_time(self):
        return datetime.datetime.now().strftime("%H:%M:%S")
    
    def handle_choice(self, choice):
        if choice == '1':
            self.apps["file_manager"].run()
        elif choice == '2':
            self.apps["settings"].run()
        elif choice == '3':
            self.apps["terminal"].run()
        elif choice == '4':
            self.apps["text_editor"].run()
        elif choice == '5':
            self.apps["about"].show()
        elif choice == '6':
            self.logout()
        else:
            print(theme.error("Invalid selection"))
            input(theme.secondary("Press Enter to continue..."))
    
    def logout(self):
        confirm = input(theme.accent("Are you sure you want to logout? (yes/no): "))
        if confirm.lower() == 'yes':
            user_manager.current_user = None
            self.running = False
