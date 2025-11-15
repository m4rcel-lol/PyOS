import os
from pathlib import Path
from system.theming import theme


class FileManager:
    def __init__(self):
        self.current_path = Path.home()
        self.running = False
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def run(self):
        self.running = True
        
        while self.running:
            self.display()
            choice = input(theme.accent("\nEnter command (h for help): ")).strip().lower()
            self.handle_input(choice)
    
    def display(self):
        self.clear_screen()
        
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("File Manager")))
        print(theme.primary("=" * 70))
        print()
        print(theme.secondary(f"Current Path: {self.current_path}"))
        print(theme.primary("-" * 70))
        print()
        
        try:
            items = sorted(self.current_path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
            
            if self.current_path != Path(self.current_path.anchor):
                print(theme.primary("📁 ../ (Parent Directory)"))
            
            for item in items:
                if item.is_dir():
                    print(theme.primary(f"📁 {item.name}/"))
                else:
                    size = item.stat().st_size
                    size_str = self._format_size(size)
                    print(theme.secondary(f"📄 {item.name} ({size_str})"))
        
        except PermissionError:
            print(theme.error("Permission denied to read this directory"))
        except Exception as e:
            print(theme.error(f"Error: {e}"))
        
        print()
        print(theme.primary("-" * 70))
    
    def handle_input(self, choice):
        if choice == 'h' or choice == 'help':
            self.show_help()
        elif choice == 'q' or choice == 'quit' or choice == 'exit':
            self.running = False
        elif choice == 'u' or choice == 'up':
            self.go_up()
        elif choice.startswith('cd '):
            path = choice[3:].strip()
            self.change_directory(path)
        elif choice.startswith('open '):
            filename = choice[5:].strip()
            self.open_file(filename)
        elif choice.startswith('create '):
            filename = choice[7:].strip()
            self.create_file(filename)
        elif choice.startswith('mkdir '):
            dirname = choice[6:].strip()
            self.create_directory(dirname)
        elif choice.startswith('delete '):
            name = choice[7:].strip()
            self.delete_item(name)
        elif choice.startswith('rename '):
            parts = choice[7:].strip().split(' to ')
            if len(parts) == 2:
                self.rename_item(parts[0].strip(), parts[1].strip())
            else:
                print(theme.error("Usage: rename <old_name> to <new_name>"))
                input(theme.secondary("Press Enter to continue..."))
        elif choice == 'home':
            self.current_path = Path.home()
        else:
            print(theme.error("Unknown command. Type 'h' for help."))
            input(theme.secondary("Press Enter to continue..."))
    
    def show_help(self):
        self.clear_screen()
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("File Manager - Help")))
        print(theme.primary("=" * 70))
        print()
        print(theme.secondary("Commands:"))
        print(theme.secondary("  h, help           - Show this help"))
        print(theme.secondary("  q, quit, exit     - Exit file manager"))
        print(theme.secondary("  u, up             - Go to parent directory"))
        print(theme.secondary("  cd <path>         - Change to directory"))
        print(theme.secondary("  open <file>       - View file contents"))
        print(theme.secondary("  create <file>     - Create new file"))
        print(theme.secondary("  mkdir <name>      - Create directory"))
        print(theme.secondary("  delete <name>     - Delete file/directory"))
        print(theme.secondary("  rename <old> to <new> - Rename item"))
        print(theme.secondary("  home              - Go to home directory"))
        print()
        print(theme.primary("=" * 70))
        input(theme.accent("\nPress Enter to continue..."))
    
    def go_up(self):
        if self.current_path != Path(self.current_path.anchor):
            self.current_path = self.current_path.parent
    
    def change_directory(self, path):
        try:
            new_path = Path(path)
            if not new_path.is_absolute():
                new_path = self.current_path / new_path
            
            if new_path.exists() and new_path.is_dir():
                self.current_path = new_path.resolve()
            else:
                print(theme.error(f"Directory not found: {path}"))
                input(theme.secondary("Press Enter to continue..."))
        except Exception as e:
            print(theme.error(f"Error: {e}"))
            input(theme.secondary("Press Enter to continue..."))
    
    def open_file(self, filename):
        try:
            file_path = self.current_path / filename
            
            if not file_path.exists():
                print(theme.error(f"File not found: {filename}"))
                input(theme.secondary("Press Enter to continue..."))
                return
            
            if file_path.is_dir():
                self.current_path = file_path
                return
            
            self.clear_screen()
            print(theme.primary("=" * 70))
            print(theme.bold(theme.accent(f"Viewing: {filename}")))
            print(theme.primary("=" * 70))
            print()
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    print(theme.secondary(content))
            except UnicodeDecodeError:
                print(theme.error("Cannot display binary file"))
            except Exception as e:
                print(theme.error(f"Error reading file: {e}"))
            
            print()
            print(theme.primary("=" * 70))
            input(theme.accent("Press Enter to continue..."))
        
        except Exception as e:
            print(theme.error(f"Error: {e}"))
            input(theme.secondary("Press Enter to continue..."))
    
    def create_file(self, filename):
        try:
            file_path = self.current_path / filename
            
            if file_path.exists():
                print(theme.error(f"File already exists: {filename}"))
                input(theme.secondary("Press Enter to continue..."))
                return
            
            file_path.touch()
            print(theme.success(f"File created: {filename}"))
            input(theme.secondary("Press Enter to continue..."))
        
        except Exception as e:
            print(theme.error(f"Error: {e}"))
            input(theme.secondary("Press Enter to continue..."))
    
    def create_directory(self, dirname):
        try:
            dir_path = self.current_path / dirname
            
            if dir_path.exists():
                print(theme.error(f"Directory already exists: {dirname}"))
                input(theme.secondary("Press Enter to continue..."))
                return
            
            dir_path.mkdir()
            print(theme.success(f"Directory created: {dirname}"))
            input(theme.secondary("Press Enter to continue..."))
        
        except Exception as e:
            print(theme.error(f"Error: {e}"))
            input(theme.secondary("Press Enter to continue..."))
    
    def delete_item(self, name):
        try:
            item_path = self.current_path / name
            
            if not item_path.exists():
                print(theme.error(f"Item not found: {name}"))
                input(theme.secondary("Press Enter to continue..."))
                return
            
            confirm = input(theme.error(f"Delete '{name}'? (yes/no): "))
            
            if confirm.lower() == 'yes':
                if item_path.is_dir():
                    item_path.rmdir()
                else:
                    item_path.unlink()
                print(theme.success(f"Deleted: {name}"))
            else:
                print(theme.secondary("Deletion cancelled"))
            
            input(theme.secondary("Press Enter to continue..."))
        
        except Exception as e:
            print(theme.error(f"Error: {e}"))
            input(theme.secondary("Press Enter to continue..."))
    
    def rename_item(self, old_name, new_name):
        try:
            old_path = self.current_path / old_name
            new_path = self.current_path / new_name
            
            if not old_path.exists():
                print(theme.error(f"Item not found: {old_name}"))
                input(theme.secondary("Press Enter to continue..."))
                return
            
            if new_path.exists():
                print(theme.error(f"Item already exists: {new_name}"))
                input(theme.secondary("Press Enter to continue..."))
                return
            
            old_path.rename(new_path)
            print(theme.success(f"Renamed '{old_name}' to '{new_name}'"))
            input(theme.secondary("Press Enter to continue..."))
        
        except Exception as e:
            print(theme.error(f"Error: {e}"))
            input(theme.secondary("Press Enter to continue..."))
    
    def _format_size(self, size):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"
