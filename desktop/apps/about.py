import os
from system.theming import theme


class About:
    def __init__(self):
        pass
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show(self):
        self.clear_screen()
        
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("About PyOS")))
        print(theme.primary("=" * 70))
        print()
        
        logo = [
            "  ____        ___  ____  ",
            r" |  _ \ _   _/ _ \/ ___| ",
            r" | |_) | | | | | \___ \ ",
            " |  __/| |_| | |_| |__) |",
            r" |_|    \__, |\___/____/ ",
            "        |___/            "
        ]
        
        for line in logo:
            print(theme.accent(line))
        
        print()
        print(theme.primary("-" * 70))
        print()
        print(theme.secondary("  PyOS - Python Operating System Simulator"))
        print(theme.secondary("  Version: 1.0.0"))
        print(theme.secondary("  A fully-featured simulated operating system written in Python"))
        print()
        print(theme.primary("-" * 70))
        print()
        print(theme.accent("Features:"))
        print(theme.secondary("  ✓ Multi-user support with authentication"))
        print(theme.secondary("  ✓ Boot menu with multiple modes"))
        print(theme.secondary("  ✓ Desktop environment with multiple applications"))
        print(theme.secondary("  ✓ Custom terminal with shell commands"))
        print(theme.secondary("  ✓ File manager for browsing and managing files"))
        print(theme.secondary("  ✓ Text editor for creating and editing files"))
        print(theme.secondary("  ✓ Settings app for system configuration"))
        print(theme.secondary("  ✓ Theming system with multiple color schemes"))
        print(theme.secondary("  ✓ Comprehensive logging system"))
        print(theme.secondary("  ✓ Permission management"))
        print()
        print(theme.primary("-" * 70))
        print()
        print(theme.accent("Technologies:"))
        print(theme.secondary("  • Pure Python implementation"))
        print(theme.secondary("  • No external dependencies required"))
        print(theme.secondary("  • Safe user-level simulation"))
        print(theme.secondary("  • Cross-platform compatible"))
        print()
        print(theme.primary("-" * 70))
        print()
        print(theme.accent("License:"))
        print(theme.secondary("  MIT License - Free and open source"))
        print()
        print(theme.primary("-" * 70))
        print()
        print(theme.accent("Developer Notes:"))
        print(theme.secondary("  This is a simulated operating system for educational purposes."))
        print(theme.secondary("  It runs entirely in user space and does not interact with"))
        print(theme.secondary("  actual hardware or system-level operations."))
        print()
        print(theme.primary("=" * 70))
        print()
        
        input(theme.accent("Press Enter to return..."))
