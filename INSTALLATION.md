# PyOS Installation Guide

## ✅ Pre-Installation Checklist

Before running PyOS, ensure you have:

- [ ] Python 3.7 or higher installed
- [ ] Terminal/Command Prompt access
- [ ] Write permissions in the PyOS directory

## 🔍 Verify Python Installation

### Windows
```cmd
python --version
```

### Linux/Mac
```bash
python3 --version
```

Expected output: `Python 3.7.x` or higher

## 📥 Installation Steps

### Step 1: Extract/Download PyOS

Ensure all files are in the PyOS directory:

```
PyOS/
├── main.py
├── README.md
├── QUICKSTART.md
├── DEVELOPER_GUIDE.md
├── boot/
├── system/
├── desktop/
└── data/
```

### Step 2: Verify File Structure

#### Windows
```cmd
dir /S
```

#### Linux/Mac
```bash
ls -R
```

You should see all subdirectories and Python files.

### Step 3: Test Installation

#### Windows
```cmd
python main.py
```

#### Linux/Mac
```bash
python3 main.py
```

or use the run scripts:

#### Windows
```cmd
run.bat
```

#### Linux/Mac
```bash
chmod +x run.sh
./run.sh
```

## 🎮 First Run

On first launch, you'll see:

1. **Boot Menu** - Select "Normal Boot" (option 0 or 1)
2. **Setup Wizard** - Complete first-time setup
3. **Login Screen** - Login with credentials you created
4. **Desktop** - Explore PyOS!

## 🐛 Troubleshooting

### Issue: "python: command not found"

**Windows Solution:**
- Try `py main.py` instead
- Or `python3 main.py`

**Linux/Mac Solution:**
- Use `python3 main.py` instead of `python`

### Issue: Import Errors

```
ModuleNotFoundError: No module named 'boot'
```

**Solution:**
Ensure you're running from the PyOS directory:
```bash
cd PyOS
python main.py
```

### Issue: Permission Denied

**Linux/Mac:**
```bash
chmod +x run.sh
chmod -R 755 .
```

### Issue: Colors Not Showing

**Solution:**
Use a modern terminal:
- Windows: Windows Terminal, ConEmu
- Mac: iTerm2, default Terminal
- Linux: GNOME Terminal, Konsole

### Issue: Data Directory Errors

**Solution:**
The `data/` directory will be auto-created. If errors persist:
```bash
mkdir -p data/logs
```

## 🔧 Manual Setup (If Auto-Setup Fails)

Create required directories:

### Windows
```cmd
mkdir data
mkdir data\logs
```

### Linux/Mac
```bash
mkdir -p data/logs
```

## 📋 System Requirements

### Minimum
- Python 3.7+
- 50 MB disk space
- Terminal with text input

### Recommended
- Python 3.8+
- Modern terminal with ANSI color support
- 100 MB disk space

## 🚀 Running PyOS

### Normal Run
```bash
python main.py
```

### With Logging
```bash
python main.py 2>&1 | tee pyos_run.log
```

### Background Run (Linux/Mac)
```bash
nohup python3 main.py &
```

## 🎯 Post-Installation

After installation, try:

1. **Boot to Normal Mode** - Full desktop experience
2. **Create Test User** - Settings → User Management
3. **Change Theme** - Settings → Change Theme
4. **Explore Terminal** - Try `help` command
5. **Read Documentation** - Check README.md

## 📚 Next Steps

1. **Read QUICKSTART.md** - 5-minute getting started guide
2. **Read README.md** - Complete documentation
3. **Read DEVELOPER_GUIDE.md** - Learn to extend PyOS
4. **Explore Applications** - Try all built-in apps

## 🔒 Security Note

PyOS is completely safe:
- ✅ No system-level access required
- ✅ No administrative privileges needed
- ✅ Runs in Python user space only
- ✅ Cannot harm your actual OS

## 📞 Support

If issues persist:

1. Check `data/logs/system_*.log` for errors
2. Try Recovery Mode from boot menu
3. Delete `data/config.json` to reset
4. Review README.md troubleshooting section

## ✅ Installation Complete!

If you can see the boot menu, installation was successful!

Enjoy PyOS! 🐍💻
