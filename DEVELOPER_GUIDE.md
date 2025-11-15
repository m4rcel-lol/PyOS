# PyOS Developer Guide

Complete guide for developers who want to extend or modify PyOS.

## 📚 Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Core Systems](#core-systems)
3. [Application Development](#application-development)
4. [Theming System](#theming-system)
5. [API Reference](#api-reference)
6. [Best Practices](#best-practices)
7. [Examples](#examples)

## 🏗️ Architecture Overview

PyOS follows a modular, layered architecture:

```
┌─────────────────────────────────────┐
│     Applications Layer              │
│  (File Manager, Terminal, etc.)     │
├─────────────────────────────────────┤
│     Desktop Environment             │
│  (Window Management, App Launcher)  │
├─────────────────────────────────────┤
│     System Services                 │
│  (Users, Config, Logging, Themes)   │
├─────────────────────────────────────┤
│     Boot System                     │
│  (Boot Menu, Animation, Login)      │
└─────────────────────────────────────┘
```

## 🔧 Core Systems

### Configuration Manager

**Location:** `system/config.py`

```python
from system.config import config_manager

# Get configuration value
theme = config_manager.get("theme", default="dark")

# Set configuration value
config_manager.set("theme", "matrix")

# Check first-time setup
if config_manager.is_first_time():
    # Run setup wizard
    pass

# Mark setup complete
config_manager.complete_setup()
```

### User Manager

**Location:** `system/user_manager.py`

```python
from system.user_manager import user_manager

# Check if users exist
if user_manager.has_users():
    # Show login
    pass

# Create user
user_manager.create_user("username", "password", is_admin=True)

# Authenticate
if user_manager.authenticate("username", "password"):
    # Login successful
    pass

# Get current user
current = user_manager.current_user

# Check admin status
if user_manager.is_admin():
    # User has admin privileges
    pass

# Delete user
user_manager.delete_user("username")

# Change password
user_manager.change_password("username", "old_pass", "new_pass")

# Reset lockout
user_manager.reset_lockout()
```

### Logger

**Location:** `system/logger.py`

```python
from system.logger import logger

# Log at different levels
logger.info("Information message")
logger.warning("Warning message")
logger.error("Error message")
logger.critical("Critical error")

# Get recent logs
recent = logger.get_recent_logs(lines=50)
```

### Permission Manager

**Location:** `system/permissions.py`

```python
from system.permissions import permission_manager

# Check if command requires admin
if permission_manager.is_admin_command("useradd"):
    # Requires admin
    pass

# Check if user can execute command
if permission_manager.can_execute("shutdown"):
    # User has permission
    pass

# Use decorators
@permission_manager.require_admin
def admin_function():
    # Only admins can call this
    pass

@permission_manager.require_login
def user_function():
    # Only logged-in users can call this
    pass
```

### Theme System

**Location:** `system/theming.py`

```python
from system.theming import theme

# Colorize text
print(theme.primary("Primary text"))
print(theme.secondary("Secondary text"))
print(theme.accent("Accent text"))
print(theme.error("Error message"))
print(theme.success("Success message"))

# Text formatting
print(theme.bold("Bold text"))
print(theme.underline("Underlined text"))

# Set theme
theme.set_theme("matrix")

# Get available themes
themes = theme.get_available_themes()

# Custom color
custom_color = theme.colorize("Custom text", "accent")
```

## 📱 Application Development

### Basic Application Template

```python
import os
from system.theming import theme
from system.logger import logger

class MyApplication:
    """
    Custom application for PyOS
    """
    
    def __init__(self):
        """Initialize application"""
        self.running = False
        self.data = []
        logger.info("MyApplication initialized")
    
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def run(self):
        """Main application loop"""
        self.running = True
        logger.info("MyApplication started")
        
        while self.running:
            self.display()
            self.handle_input()
        
        logger.info("MyApplication closed")
    
    def display(self):
        """Display application UI"""
        self.clear_screen()
        
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("My Application")))
        print(theme.primary("=" * 70))
        print()
        
        # Your UI code here
        print(theme.secondary("Application content goes here"))
        
        print()
        print(theme.primary("=" * 70))
    
    def handle_input(self):
        """Handle user input"""
        choice = input(theme.accent("\nEnter command (h for help, q to quit): ")).strip().lower()
        
        if choice == 'h':
            self.show_help()
        elif choice == 'q':
            self.running = False
        else:
            print(theme.error("Unknown command"))
            input(theme.secondary("Press Enter to continue..."))
    
    def show_help(self):
        """Show help information"""
        self.clear_screen()
        print(theme.accent("Help - My Application"))
        print(theme.primary("-" * 70))
        print(theme.secondary("h - Show this help"))
        print(theme.secondary("q - Quit application"))
        print(theme.primary("-" * 70))
        input(theme.accent("\nPress Enter to continue..."))
```

### Integrating into Desktop

1. **Add to `desktop/apps/` directory**
2. **Import in `desktop/environment.py`:**

```python
from desktop.apps.my_application import MyApplication

class DesktopEnvironment:
    def __init__(self):
        self.apps = {
            "file_manager": FileManager(),
            "settings": Settings(),
            "terminal": Terminal(),
            "text_editor": TextEditor(),
            "about": About(),
            "my_app": MyApplication()  # Add your app
        }
```

3. **Add menu option in display methods:**

```python
def _display_standard(self):
    # ... existing code ...
    apps = [
        ("1", "📁 File Manager", "Browse and manage files"),
        ("2", "⚙️  Settings", "Configure system settings"),
        ("3", "💻 Terminal", "Command line interface"),
        ("4", "📝 Text Editor", "Create and edit text files"),
        ("5", "ℹ️  About", "About PyOS"),
        ("6", "🎮 My App", "My custom application"),  # Add this
        ("7", "🚪 Logout", "Return to login screen")
    ]
```

4. **Add handler in `handle_choice` method:**

```python
def handle_choice(self, choice):
    if choice == '1':
        self.apps["file_manager"].run()
    # ... other choices ...
    elif choice == '6':
        self.apps["my_app"].run()  # Add this
    elif choice == '7':
        self.logout()
```

## 🎨 Theming System

### Creating Custom Themes

Edit `system/theming.py`:

```python
THEMES = {
    "dark": { ... },
    "light": { ... },
    "matrix": { ... },
    "ocean": { ... },
    "custom_theme": {
        "primary": "bright_magenta",      # Main UI elements
        "secondary": "white",             # Normal text
        "accent": "bright_yellow",        # Highlights/selections
        "background": "black",            # Background color
        "error": "bright_red",            # Error messages
        "success": "bright_green"         # Success messages
    }
}
```

### Available Colors

```python
COLORS = {
    "black", "red", "green", "yellow",
    "blue", "magenta", "cyan", "white",
    "bright_black", "bright_red", "bright_green",
    "bright_yellow", "bright_blue", "bright_magenta",
    "bright_cyan", "bright_white",
    "reset", "bold", "underline"
}
```

## 📖 API Reference

### Configuration API

```python
config_manager.get(key, default=None)
config_manager.set(key, value)
config_manager.is_first_time()
config_manager.complete_setup()
config_manager.save_config()
```

### User Management API

```python
user_manager.create_user(username, password, is_admin=False)
user_manager.delete_user(username)
user_manager.authenticate(username, password)
user_manager.change_password(username, old_password, new_password)
user_manager.has_users()
user_manager.is_admin(username=None)
user_manager.get_all_users()
user_manager.reset_lockout()
```

### Logger API

```python
logger.info(message)
logger.warning(message)
logger.error(message)
logger.critical(message)
logger.get_recent_logs(lines=50)
```

### Theme API

```python
theme.set_theme(theme_name)
theme.get_available_themes()
theme.colorize(text, color_type)
theme.primary(text)
theme.secondary(text)
theme.accent(text)
theme.error(text)
theme.success(text)
theme.bold(text)
theme.underline(text)
```

### Permission API

```python
permission_manager.is_admin_command(command)
permission_manager.can_execute(command)
permission_manager.require_admin(func)  # Decorator
permission_manager.require_login(func)  # Decorator
```

## ✅ Best Practices

### 1. Error Handling

```python
try:
    # Your code
    risky_operation()
except FileNotFoundError:
    print(theme.error("File not found"))
    logger.error("File operation failed: file not found")
except PermissionError:
    print(theme.error("Permission denied"))
    logger.error("Permission denied for operation")
except Exception as e:
    print(theme.error(f"Unexpected error: {e}"))
    logger.error(f"Unexpected error: {e}")
```

### 2. Logging

```python
# Log important events
logger.info("Application started")
logger.warning("Configuration file missing, using defaults")
logger.error("Failed to save data")
logger.critical("System corruption detected")
```

### 3. User Feedback

```python
# Always provide feedback
print(theme.success("✓ Operation completed successfully"))
print(theme.error("✗ Operation failed"))
print(theme.accent("Processing..."))
```

### 4. Input Validation

```python
def get_user_input(prompt, validator=None):
    while True:
        value = input(theme.accent(prompt)).strip()
        
        if not value:
            print(theme.error("Input cannot be empty"))
            continue
        
        if validator and not validator(value):
            print(theme.error("Invalid input"))
            continue
        
        return value
```

### 5. Clean Exit

```python
def run(self):
    self.running = True
    
    try:
        while self.running:
            self.main_loop()
    except KeyboardInterrupt:
        print(theme.secondary("\nExiting..."))
    except Exception as e:
        logger.error(f"Application error: {e}")
    finally:
        self.cleanup()
```

## 💡 Examples

### Example 1: Simple Calculator App

```python
import os
from system.theming import theme
from system.logger import logger

class Calculator:
    def __init__(self):
        self.running = False
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def run(self):
        self.running = True
        
        while self.running:
            self.clear_screen()
            print(theme.primary("=" * 70))
            print(theme.bold(theme.accent("Calculator")))
            print(theme.primary("=" * 70))
            print()
            
            print(theme.secondary("Enter calculation or 'q' to quit"))
            expr = input(theme.accent("> ")).strip()
            
            if expr.lower() == 'q':
                self.running = False
                continue
            
            try:
                result = eval(expr)
                print()
                print(theme.success(f"Result: {result}"))
                logger.info(f"Calculation: {expr} = {result}")
            except Exception as e:
                print()
                print(theme.error(f"Error: {e}"))
                logger.error(f"Calculation error: {expr}")
            
            print()
            input(theme.secondary("Press Enter to continue..."))
```

### Example 2: Note-Taking App

```python
import os
from pathlib import Path
from system.theming import theme
from system.logger import logger

class NotesApp:
    def __init__(self):
        self.notes_dir = Path.home() / "PyOS_Notes"
        self.notes_dir.mkdir(exist_ok=True)
        self.running = False
    
    def run(self):
        self.running = True
        
        while self.running:
            self.display_menu()
            choice = input(theme.accent("Choose option: ")).strip()
            self.handle_choice(choice)
    
    def display_menu(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("Notes Application")))
        print(theme.primary("=" * 70))
        print()
        print(theme.secondary("1. Create Note"))
        print(theme.secondary("2. View Notes"))
        print(theme.secondary("3. Delete Note"))
        print(theme.secondary("4. Exit"))
        print()
    
    def handle_choice(self, choice):
        if choice == '1':
            self.create_note()
        elif choice == '2':
            self.view_notes()
        elif choice == '3':
            self.delete_note()
        elif choice == '4':
            self.running = False
    
    def create_note(self):
        title = input(theme.accent("\nNote title: "))
        content = input(theme.accent("Note content: "))
        
        note_file = self.notes_dir / f"{title}.txt"
        note_file.write_text(content)
        
        print(theme.success(f"✓ Note '{title}' created"))
        logger.info(f"Note created: {title}")
        input(theme.secondary("Press Enter to continue..."))
    
    def view_notes(self):
        notes = list(self.notes_dir.glob("*.txt"))
        
        if not notes:
            print(theme.secondary("\nNo notes found"))
            input(theme.secondary("Press Enter to continue..."))
            return
        
        print()
        for i, note in enumerate(notes, 1):
            print(theme.secondary(f"{i}. {note.stem}"))
        
        print()
        choice = input(theme.accent("Select note to view (0 to cancel): "))
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(notes):
                content = notes[idx].read_text()
                print()
                print(theme.accent(f"--- {notes[idx].stem} ---"))
                print(theme.secondary(content))
        except:
            pass
        
        print()
        input(theme.secondary("Press Enter to continue..."))
    
    def delete_note(self):
        notes = list(self.notes_dir.glob("*.txt"))
        
        if not notes:
            print(theme.secondary("\nNo notes found"))
            input(theme.secondary("Press Enter to continue..."))
            return
        
        print()
        for i, note in enumerate(notes, 1):
            print(theme.secondary(f"{i}. {note.stem}"))
        
        print()
        choice = input(theme.accent("Select note to delete (0 to cancel): "))
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(notes):
                notes[idx].unlink()
                print(theme.success(f"✓ Note deleted"))
                logger.info(f"Note deleted: {notes[idx].stem}")
        except:
            pass
        
        input(theme.secondary("Press Enter to continue..."))
```

### Example 3: Adding Terminal Command

Edit `desktop/apps/terminal.py`:

```python
def _execute_command(self, command, safe_mode=False):
    commands = {
        # ... existing commands ...
        "calc": self._cmd_calc,
        "date": self._cmd_date,
        "uptime": self._cmd_uptime,
    }
    # ... rest of method ...

def _cmd_calc(self, args):
    """Simple calculator command"""
    if not args:
        print(theme.error("Usage: calc <expression>"))
        return
    
    try:
        expr = " ".join(args)
        result = eval(expr)
        print(theme.success(f"{expr} = {result}"))
    except Exception as e:
        print(theme.error(f"Calculation error: {e}"))

def _cmd_date(self, args):
    """Show current date and time"""
    import datetime
    now = datetime.datetime.now()
    print(theme.secondary(now.strftime("%Y-%m-%d %H:%M:%S")))

def _cmd_uptime(self, args):
    """Show system uptime (simulated)"""
    import time
    import datetime
    
    # Calculate uptime from first log entry
    from system.logger import logger
    logs = logger.get_recent_logs(1000)
    
    if logs:
        first_log = logs[0]
        # Parse timestamp from log
        print(theme.secondary("System has been running since startup"))
    else:
        print(theme.secondary("Uptime: Unknown"))
```

## 🎯 Testing Your Extensions

1. **Test in Shell Mode** - Boot into shell mode to test terminal commands
2. **Test in Safe Mode** - Ensure core functionality works
3. **Test as Admin** - Verify permission-based features
4. **Test as Regular User** - Ensure proper permission denial
5. **Check Logs** - Review `data/logs/` for errors
6. **Test Theme Switching** - Ensure UI works in all themes

## 🐛 Debugging Tips

1. **Enable verbose logging:**
```python
logger.info(f"Debug: variable_value = {variable_value}")
```

2. **Use try-except blocks:**
```python
try:
    risky_operation()
except Exception as e:
    logger.error(f"Error in operation: {e}")
    import traceback
    logger.error(traceback.format_exc())
```

3. **Check configuration:**
```python
print(f"Config: {config_manager.config}")
print(f"Current user: {user_manager.current_user}")
```

4. **Test in Recovery Mode** - Access logs and reset configuration

Happy coding! 🚀
