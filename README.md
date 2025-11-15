# PyOS - Python Operating System Simulator

A fully-functional, simulated desktop operating system written in pure Python. PyOS provides a complete OS experience including boot system, user management, desktop environment, and multiple applications - all running safely in user space.

## 🎯 Features

### Core System
- **Boot Manager** - Choose between Normal Boot, Safe Mode, Shell Mode, and Recovery
- **Boot Animations** - Beautiful ASCII animations with configurable speed
- **User Management** - Multi-user support with authentication and permissions
- **First-Time Setup** - Guided wizard for initial configuration
- **Theming System** - Multiple color themes (Dark, Light, Matrix, Ocean)
- **Logging System** - Comprehensive system logging for debugging
- **Permission Manager** - Role-based access control (Admin/User)

### Desktop Environment
- **Standard Desktop** - Full-featured desktop with application launcher
- **Multiple Layouts** - Choose between Standard, Minimal, or Classic layouts
- **Status Bar** - Real-time system information display

### Applications

#### 📁 File Manager
- Browse directories with intuitive navigation
- Create, delete, and rename files/folders
- View file contents and metadata
- Formatted file size display

#### 💻 Terminal
- Custom shell with 20+ built-in commands
- Command history tracking
- Full filesystem navigation
- User and system management commands
- Permission-aware command execution

#### 📝 Text Editor
- Create and edit text files
- Line-numbered display
- Save/Open functionality
- Multi-file support

#### ⚙️ Settings
- Change themes and layouts
- User management (create/delete users)
- Password management
- View system info and logs
- Configure boot animation speed

#### ℹ️ About
- System information
- Feature overview
- Version details

## 📁 Project Structure

```
PyOS/
│
├── main.py                      # Main entry point
│
├── boot/
│   ├── boot_menu.py            # Boot menu with keyboard navigation
│   ├── boot_animation.py       # Boot and shutdown animations
│   ├── shell_boot.py           # Shell/Safe/Recovery modes
│   ├── setup_wizard.py         # First-time setup wizard
│   └── login.py                # Login screen with lockout
│
├── system/
│   ├── config.py               # Configuration management
│   ├── user_manager.py         # User authentication & management
│   ├── theming.py              # Theme engine with color schemes
│   ├── logger.py               # System logging
│   └── permissions.py          # Permission management
│
├── desktop/
│   ├── environment.py          # Desktop environment
│   └── apps/
│       ├── file_manager.py     # File browsing application
│       ├── settings.py         # System settings application
│       ├── terminal.py         # Terminal/shell application
│       ├── text_editor.py      # Text editing application
│       └── about.py            # About system application
│
├── data/
│   ├── config.json             # System configuration (auto-generated)
│   ├── users.json              # User database (auto-generated)
│   └── logs/                   # System logs directory
│       └── system_*.log        # Daily log files
│
└── README.md                    # This file
```

## 🚀 Installation & Running

### Requirements
- Python 3.7 or higher
- No external dependencies required!

### Running PyOS

1. Navigate to the PyOS directory:
```bash
cd PyOS
```

2. Run the OS:
```bash
python main.py
```

### First Run

On first launch, you'll be guided through setup:
1. Create your administrator account
2. Choose a theme (Dark, Light, Matrix, or Ocean)
3. Select desktop layout (Standard, Minimal, or Classic)

## 🎮 Usage Guide

### Boot Menu Navigation

**Windows:**
- Use arrow keys (↑/↓) or W/S to navigate
- Press Enter to select

**Linux/Mac:**
- Use arrow keys or W/S to navigate
- Press Enter to select

**Fallback Mode:**
- Enter option number (0-3)

### Boot Options

1. **Normal Boot** - Full desktop experience
2. **Safe Mode** - Limited terminal with core commands only
3. **Shell Mode** - Full terminal access without desktop
4. **Recovery/Setup** - System recovery and user management

### Terminal Commands

#### File System Commands
```bash
ls / dir          # List directory contents
cd <path>         # Change directory
pwd               # Print working directory
cat <file>        # Display file contents
mkdir <name>      # Create directory
rmdir <name>      # Remove directory
touch <file>      # Create empty file
rm <file>         # Remove file
```

#### System Commands
```bash
help              # Show command help
clear / cls       # Clear screen
echo <text>       # Print text
history           # Show command history
systeminfo        # Display system information
whoami            # Display current user
themechange       # Change system theme
exit              # Exit terminal
```

#### Administrator Commands
```bash
useradd           # Create new user
userdel           # Delete user
reboot            # Reboot system
shutdown          # Shutdown system
```

### Keyboard Shortcuts

- **Ctrl+C** - Cancel current operation (doesn't exit)
- **Enter** - Confirm/Execute
- **Type 'exit'** - Exit from terminal/applications

## 🎨 Themes

PyOS comes with 4 built-in themes:

- **Dark** - Classic dark mode with cyan accents
- **Light** - Bright theme with blue accents
- **Matrix** - Green terminal aesthetic
- **Ocean** - Blue water-inspired colors

Change themes in Settings or use the `themechange` terminal command.

## 🔧 Configuration

Configuration is stored in `data/config.json`:

```json
{
    "first_time_setup": false,
    "theme": "dark",
    "desktop_layout": "standard",
    "boot_animation_speed": 0.05,
    "lockout_attempts": 3
}
```

## 👥 User Management

### Creating Users
- During setup (first user is admin)
- Settings → User Management (admin only)
- Terminal: `useradd <username>` (admin only)

### User Types
- **Administrator** - Full system access
- **Standard User** - Limited permissions

### Security Features
- Password hashing (SHA-256)
- Login attempt lockout (3 attempts)
- Permission-based command execution

## 📊 Logging

All system events are logged to `data/logs/system_YYYYMMDD.log`:

```
[2024-01-15 10:30:45] [INFO] PyOS starting...
[2024-01-15 10:30:50] [INFO] User logged in: admin
[2024-01-15 10:31:20] [INFO] Theme changed to matrix
```

View logs in Settings → View Logs or Recovery Mode.

## 🛠️ Extending PyOS

### Creating Custom Applications

1. Create a new file in `desktop/apps/`:

```python
import os
from system.theming import theme

class MyApp:
    def __init__(self):
        pass
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def run(self):
        self.clear_screen()
        print(theme.accent("My Custom App"))
        # Your app logic here
        input(theme.secondary("Press Enter to continue..."))
```

2. Register in `desktop/environment.py`:

```python
from desktop.apps.my_app import MyApp

class DesktopEnvironment:
    def __init__(self):
        self.apps = {
            # ... existing apps ...
            "my_app": MyApp()
        }
```

3. Add menu option in desktop display methods

### Adding Terminal Commands

Edit `desktop/apps/terminal.py`:

```python
def _execute_command(self, command, safe_mode=False):
    commands = {
        # ... existing commands ...
        "mycommand": self._cmd_mycommand
    }

def _cmd_mycommand(self, args):
    print(theme.success("My custom command executed!"))
```

### Creating Custom Themes

Edit `system/theming.py`:

```python
THEMES = {
    # ... existing themes ...
    "custom": {
        "primary": "bright_magenta",
        "secondary": "white",
        "accent": "bright_yellow",
        "background": "black",
        "error": "bright_red",
        "success": "bright_green"
    }
}
```

## 🔒 Safety Notes

PyOS is a **simulation only** and:
- ✅ Runs entirely in Python user space
- ✅ Safe to run on any system
- ✅ No hardware interaction
- ✅ No system-level permissions required
- ✅ Cannot damage your actual OS
- ✅ File operations limited to accessible directories

## 🐛 Troubleshooting

### Issue: Colors not displaying
- Ensure terminal supports ANSI color codes
- Try Windows Terminal or modern terminal emulator

### Issue: Keyboard navigation not working
- Fallback numeric input is always available
- Enter option number directly

### Issue: Login locked
- Restart PyOS (resets lockout counter)
- Use Recovery Mode to reset failed attempts

### Issue: Permission denied errors
- Check if user has admin privileges
- Some commands require administrator access

## 📝 License

MIT License - Free and open source

## 🎓 Educational Purpose

PyOS is designed for:
- Learning Python programming
- Understanding OS concepts
- Exploring system design
- Teaching file systems and user management
- Demonstrating modular architecture

## 🚀 Future Enhancement Ideas

- Virtual filesystem (contained environment)
- Process simulation with "running" apps
- Networking simulation (virtual network stack)
- Package manager for installing apps
- Scripting support (.pyos scripts)
- GUI mode using tkinter
- Multi-window support
- Plugin system for extensions
- Configuration backup/restore
- System update mechanism

## 📞 Support

For issues or questions:
1. Check the logs in `data/logs/`
2. Review this README
3. Try Recovery Mode for system reset

## 🎉 Credits

PyOS - A complete operating system simulation in pure Python.

Enjoy exploring PyOS! 🐍💻
