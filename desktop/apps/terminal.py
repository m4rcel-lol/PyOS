import os
import shutil
from pathlib import Path
from system.theming import theme
from system.user_manager import user_manager
from system.logger import logger
from system.permissions import permission_manager
from system.config import config_manager


class Terminal:
    def __init__(self):
        self.current_dir = Path.home()
        self.history = []
        self.running = True
    
    def run(self, shell_mode=False, safe_mode=False):
        self.running = True
        
        while self.running:
            try:
                prompt = self._get_prompt()
                command = input(prompt).strip()
                
                if command:
                    self.history.append(command)
                    self._execute_command(command, safe_mode)
                
                if not self.running and (shell_mode or safe_mode):
                    break
                    
            except KeyboardInterrupt:
                print()
                print(theme.secondary("Use 'exit' to quit terminal"))
            except EOFError:
                break
    
    def _get_prompt(self):
        user = user_manager.current_user or "guest"
        cwd = str(self.current_dir).replace(str(Path.home()), "~")
        return theme.accent(f"{user}@PyOS") + theme.secondary(":") + theme.primary(cwd) + theme.secondary("$ ")
    
    def _execute_command(self, command, safe_mode=False):
        parts = command.split()
        if not parts:
            return
        
        cmd = parts[0].lower()
        args = parts[1:]
        
        commands = {
            "help": self._cmd_help,
            "ls": self._cmd_ls,
            "dir": self._cmd_ls,
            "cd": self._cmd_cd,
            "pwd": self._cmd_pwd,
            "cat": self._cmd_cat,
            "clear": self._cmd_clear,
            "cls": self._cmd_clear,
            "echo": self._cmd_echo,
            "history": self._cmd_history,
            "systeminfo": self._cmd_systeminfo,
            "whoami": self._cmd_whoami,
            "exit": self._cmd_exit,
            "mkdir": self._cmd_mkdir,
            "rmdir": self._cmd_rmdir,
            "touch": self._cmd_touch,
            "rm": self._cmd_rm,
            "useradd": self._cmd_useradd,
            "userdel": self._cmd_userdel,
            "themechange": self._cmd_themechange,
            "reboot": self._cmd_reboot,
            "shutdown": self._cmd_shutdown,
        }
        
        if safe_mode and cmd not in ["help", "ls", "dir", "pwd", "cat", "clear", "cls", "history", "systeminfo", "whoami", "exit"]:
            print(theme.error(f"Command '{cmd}' not available in safe mode"))
            return
        
        if cmd in commands:
            if permission_manager.is_admin_command(cmd) and not user_manager.is_admin():
                print(theme.error(f"Permission denied: '{cmd}' requires administrator privileges"))
                logger.warning(f"Unauthorized command attempt: {cmd} by {user_manager.current_user}")
            else:
                commands[cmd](args)
        else:
            print(theme.error(f"Command not found: {cmd}"))
            print(theme.secondary("Type 'help' for available commands"))
    
    def _cmd_help(self, args):
        print()
        print(theme.accent("Available Commands:"))
        print(theme.primary("-" * 60))
        print(theme.secondary("  help          - Show this help message"))
        print(theme.secondary("  ls/dir        - List directory contents"))
        print(theme.secondary("  cd <path>     - Change directory"))
        print(theme.secondary("  pwd           - Print working directory"))
        print(theme.secondary("  cat <file>    - Display file contents"))
        print(theme.secondary("  mkdir <name>  - Create directory"))
        print(theme.secondary("  rmdir <name>  - Remove directory"))
        print(theme.secondary("  touch <file>  - Create empty file"))
        print(theme.secondary("  rm <file>     - Remove file"))
        print(theme.secondary("  echo <text>   - Print text"))
        print(theme.secondary("  clear/cls     - Clear screen"))
        print(theme.secondary("  history       - Show command history"))
        print(theme.secondary("  systeminfo    - Display system information"))
        print(theme.secondary("  whoami        - Display current user"))
        print(theme.secondary("  themechange   - Change system theme"))
        print(theme.secondary("  exit          - Exit terminal"))
        print()
        print(theme.accent("Administrator Commands:"))
        print(theme.primary("-" * 60))
        print(theme.secondary("  useradd       - Create new user"))
        print(theme.secondary("  userdel       - Delete user"))
        print(theme.secondary("  reboot        - Reboot system"))
        print(theme.secondary("  shutdown      - Shutdown system"))
        print(theme.primary("-" * 60))
    
    def _cmd_ls(self, args):
        try:
            path = Path(args[0]) if args else self.current_dir
            if not path.is_absolute():
                path = self.current_dir / path
            
            if not path.exists():
                print(theme.error(f"Path not found: {path}"))
                return
            
            if path.is_file():
                print(theme.secondary(path.name))
                return
            
            items = sorted(path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
            
            for item in items:
                if item.is_dir():
                    print(theme.primary(f"📁 {item.name}/"))
                else:
                    size = item.stat().st_size
                    print(theme.secondary(f"📄 {item.name} ({size} bytes)"))
        except Exception as e:
            print(theme.error(f"Error: {e}"))
    
    def _cmd_cd(self, args):
        if not args:
            self.current_dir = Path.home()
            return
        
        target = args[0]
        
        if target == "~":
            self.current_dir = Path.home()
        elif target == "..":
            self.current_dir = self.current_dir.parent
        else:
            new_path = Path(target)
            if not new_path.is_absolute():
                new_path = self.current_dir / new_path
            
            if new_path.exists() and new_path.is_dir():
                self.current_dir = new_path.resolve()
            else:
                print(theme.error(f"Directory not found: {target}"))
    
    def _cmd_pwd(self, args):
        print(theme.secondary(str(self.current_dir)))
    
    def _cmd_cat(self, args):
        if not args:
            print(theme.error("Usage: cat <file>"))
            return
        
        file_path = Path(args[0])
        if not file_path.is_absolute():
            file_path = self.current_dir / file_path
        
        try:
            if not file_path.exists():
                print(theme.error(f"File not found: {args[0]}"))
                return
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                print(theme.secondary(content))
        except Exception as e:
            print(theme.error(f"Error reading file: {e}"))
    
    def _cmd_clear(self, args):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def _cmd_echo(self, args):
        print(theme.secondary(" ".join(args)))
    
    def _cmd_history(self, args):
        for i, cmd in enumerate(self.history, 1):
            print(theme.secondary(f"{i:4d}  {cmd}"))
    
    def _cmd_systeminfo(self, args):
        import platform
        print()
        print(theme.accent("System Information:"))
        print(theme.primary("-" * 60))
        print(theme.secondary(f"  OS: PyOS v1.0"))
        print(theme.secondary(f"  Host Platform: {platform.system()} {platform.release()}"))
        print(theme.secondary(f"  Python Version: {platform.python_version()}"))
        print(theme.secondary(f"  Current User: {user_manager.current_user}"))
        print(theme.secondary(f"  Theme: {config_manager.get('theme')}"))
        print(theme.secondary(f"  Layout: {config_manager.get('desktop_layout')}"))
        print(theme.primary("-" * 60))
    
    def _cmd_whoami(self, args):
        user = user_manager.current_user or "guest"
        admin_status = " (Administrator)" if user_manager.is_admin() else ""
        print(theme.secondary(f"{user}{admin_status}"))
    
    def _cmd_exit(self, args):
        self.running = False
    
    def _cmd_mkdir(self, args):
        if not args:
            print(theme.error("Usage: mkdir <directory_name>"))
            return
        
        dir_path = Path(args[0])
        if not dir_path.is_absolute():
            dir_path = self.current_dir / dir_path
        
        try:
            dir_path.mkdir(parents=True, exist_ok=True)
            print(theme.success(f"Directory created: {args[0]}"))
        except Exception as e:
            print(theme.error(f"Error: {e}"))
    
    def _cmd_rmdir(self, args):
        if not args:
            print(theme.error("Usage: rmdir <directory_name>"))
            return
        
        dir_path = Path(args[0])
        if not dir_path.is_absolute():
            dir_path = self.current_dir / dir_path
        
        try:
            if dir_path.exists() and dir_path.is_dir():
                dir_path.rmdir()
                print(theme.success(f"Directory removed: {args[0]}"))
            else:
                print(theme.error(f"Directory not found: {args[0]}"))
        except Exception as e:
            print(theme.error(f"Error: {e}"))
    
    def _cmd_touch(self, args):
        if not args:
            print(theme.error("Usage: touch <filename>"))
            return
        
        file_path = Path(args[0])
        if not file_path.is_absolute():
            file_path = self.current_dir / file_path
        
        try:
            file_path.touch()
            print(theme.success(f"File created: {args[0]}"))
        except Exception as e:
            print(theme.error(f"Error: {e}"))
    
    def _cmd_rm(self, args):
        if not args:
            print(theme.error("Usage: rm <filename>"))
            return
        
        file_path = Path(args[0])
        if not file_path.is_absolute():
            file_path = self.current_dir / file_path
        
        try:
            if file_path.exists() and file_path.is_file():
                file_path.unlink()
                print(theme.success(f"File removed: {args[0]}"))
            else:
                print(theme.error(f"File not found: {args[0]}"))
        except Exception as e:
            print(theme.error(f"Error: {e}"))
    
    def _cmd_useradd(self, args):
        if not args:
            print(theme.error("Usage: useradd <username>"))
            return
        
        username = args[0]
        password = input(theme.secondary("Enter password for new user: "))
        
        if user_manager.create_user(username, password):
            print(theme.success(f"User '{username}' created successfully"))
        else:
            print(theme.error(f"Failed to create user '{username}'"))
    
    def _cmd_userdel(self, args):
        if not args:
            print(theme.error("Usage: userdel <username>"))
            return
        
        username = args[0]
        
        if username == user_manager.current_user:
            print(theme.error("Cannot delete currently logged-in user"))
            return
        
        confirm = input(theme.error(f"Delete user '{username}'? (yes/no): "))
        if confirm.lower() == "yes":
            if user_manager.delete_user(username):
                print(theme.success(f"User '{username}' deleted"))
            else:
                print(theme.error(f"User '{username}' not found"))
    
    def _cmd_themechange(self, args):
        available = theme.get_available_themes()
        print()
        print(theme.accent("Available Themes:"))
        for i, t in enumerate(available, 1):
            print(theme.secondary(f"  {i}. {t}"))
        
        print()
        choice = input(theme.accent("Select theme number: "))
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(available):
                new_theme = available[idx]
                theme.set_theme(new_theme)
                print(theme.success(f"Theme changed to '{new_theme}'"))
            else:
                print(theme.error("Invalid choice"))
        except ValueError:
            print(theme.error("Please enter a valid number"))
    
    def _cmd_reboot(self, args):
        print(theme.accent("Rebooting system..."))
        self.running = False
        raise SystemExit(100)
    
    def _cmd_shutdown(self, args):
        print(theme.accent("Shutting down system..."))
        self.running = False
        raise SystemExit(0)
