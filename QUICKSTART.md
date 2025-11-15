# PyOS Quick Start Guide

Get up and running with PyOS in 5 minutes!

## 🚀 Installation

1. **Ensure Python 3.7+ is installed:**
```bash
python --version
```

2. **Navigate to PyOS directory:**
```bash
cd PyOS
```

3. **Run PyOS:**
```bash
python main.py
```

## 📋 First-Time Setup

### Step 1: Boot Menu
When you first run PyOS, you'll see the boot menu. Use arrow keys (or W/S) to select "Normal Boot" and press Enter.

### Step 2: Setup Wizard
1. **Create Admin Account:**
   - Enter a username (3+ characters, alphanumeric)
   - Enter a password (4+ characters)
   - Confirm password

2. **Choose Theme:**
   - 1 = Dark (default)
   - 2 = Light
   - 3 = Matrix
   - 4 = Ocean

3. **Choose Layout:**
   - 1 = Standard (recommended)
   - 2 = Minimal
   - 3 = Classic

### Step 3: Login
- Enter the username you just created
- Enter your password
- You'll be logged into the desktop!

## 🖥️ Desktop Overview

After login, you'll see 6 application options:

1. **📁 File Manager** - Browse your files
2. **⚙️ Settings** - Configure PyOS
3. **💻 Terminal** - Run commands
4. **📝 Text Editor** - Edit text files
5. **ℹ️ About** - System information
6. **🚪 Logout** - Return to login

## 🔥 Try These First

### Explore the Terminal
1. Select option **3** (Terminal)
2. Try these commands:
```bash
help          # See all available commands
systeminfo    # View system details
ls            # List current directory
cd Desktop    # Change to Desktop directory
mkdir test    # Create a test folder
touch hello.txt  # Create a test file
echo Hello PyOS   # Print text
clear         # Clear screen
exit          # Exit terminal
```

### Create a Text File
1. Select option **4** (Text Editor)
2. Press **e** to edit
3. Type some text, then type `!done` on a new line
4. Press **s** to save
5. Enter a filename like `mynotes.txt`
6. Press **q** to quit

### Browse Files
1. Select option **1** (File Manager)
2. Navigate with commands:
   - `home` - Go to home directory
   - `cd Desktop` - Enter Desktop folder
   - `u` - Go up one level
   - `open filename` - View a file
   - `h` - Help menu
   - `q` - Quit

### Change Theme
1. Select option **2** (Settings)
2. Enter **1** (Change Theme)
3. Select a new theme (1-4)
4. See the colors change!

## 🎮 Boot Options

Restart PyOS and try different boot modes:

### Normal Boot
- Full desktop environment
- All applications available
- Default mode

### Safe Mode
- Minimal terminal environment
- Only basic commands work
- For troubleshooting

### Shell Mode
- Full terminal access
- All commands available
- No desktop GUI

### Recovery Mode
1. View system logs
2. Reset configuration
3. Manage users
4. Fix login issues

## ⌨️ Essential Commands

### Terminal Commands
```bash
# Navigation
ls            # List files
cd <path>     # Change directory
pwd           # Show current path
cd ..         # Go up one level
cd ~          # Go to home

# File Operations
cat <file>    # View file
touch <file>  # Create file
mkdir <name>  # Create folder
rm <file>     # Delete file

# System
systeminfo    # System details
whoami        # Current user
history       # Command history
clear         # Clear screen
themechange   # Change theme
exit          # Exit terminal
```

### Admin Commands (requires admin user)
```bash
useradd       # Create new user
userdel       # Delete user
shutdown      # Shutdown system
reboot        # Restart system
```

## 🎨 Customization

### Change Theme
- Settings → Change Theme
- Or use terminal command: `themechange`

### Change Layout
- Settings → Change Desktop Layout

### Adjust Boot Speed
- Settings → Boot Animation Speed
- Lower = faster, Higher = slower

### Create New User
- Settings → User Management → Create User
- Or terminal: `useradd username` (admin only)

## 🔐 User Management

### As Administrator
- Create users: Settings → User Management
- Delete users: Settings → User Management
- View all users: Recovery Mode → User Management

### Change Password
- Settings → Change Password
- Enter current password
- Enter new password twice

## 🐛 Common Issues

### "Too many failed attempts"
- **Solution:** Reboot PyOS (resets lockout)
- Or use Recovery Mode → Reset Failed Attempts

### Colors not showing
- **Solution:** Use a modern terminal (Windows Terminal, iTerm2, etc.)

### Keyboard navigation not working
- **Solution:** Just type the option number instead

### Permission denied
- **Solution:** Log in as admin user or use `useradd` in Recovery Mode

## 💡 Pro Tips

1. **Quick Navigation:**
   - Type `cd ~` to go home from anywhere
   - Use `cd ..` to go up directories

2. **View Logs:**
   - Settings → View Logs
   - Or Recovery Mode → View System Logs

3. **Reset Everything:**
   - Boot to Recovery Mode
   - Select "Reset Configuration"

4. **Explore Commands:**
   - Terminal → `help`
   - Shows all available commands

5. **Safe Testing:**
   - PyOS is completely safe - it can't harm your real OS
   - Experiment freely!

## 📚 Next Steps

1. **Read the full README.md** - Comprehensive documentation
2. **Check DEVELOPER_GUIDE.md** - Build your own apps
3. **Explore all applications** - File Manager, Text Editor, etc.
4. **Try all boot modes** - Normal, Safe, Shell, Recovery
5. **Create multiple users** - Test permission system

## 🎯 Sample Workflow

Here's a complete workflow to try:

```bash
# 1. Boot PyOS and login

# 2. Open Terminal (option 3)
mkdir my_project
cd my_project
touch readme.txt
ls
exit

# 3. Open Text Editor (option 4)
# Press 'o' to open
# Enter: readme.txt
# Press 'e' to edit
# Type: "This is my PyOS project"
# Type: !done
# Press 's' to save
# Press 'q' to quit

# 4. Open File Manager (option 1)
cd my_project
open readme.txt
# View your file!
# Press 'q' to quit

# 5. Open Settings (option 2)
# Change theme to Matrix
# View system info
# Check logs
# Back to desktop

# 6. Logout (option 6)
```

## 🎉 You're Ready!

You now know the basics of PyOS. Explore, experiment, and have fun!

For detailed information, see:
- **README.md** - Full documentation
- **DEVELOPER_GUIDE.md** - Extension guide

Enjoy PyOS! 🐍💻
