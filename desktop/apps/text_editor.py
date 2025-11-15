import os
from pathlib import Path
from system.theming import theme


class TextEditor:
    def __init__(self):
        self.current_file = None
        self.content = []
        self.modified = False
        self.running = False
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def run(self, filename=None):
        self.running = True
        
        if filename:
            self.open_file(filename)
        
        while self.running:
            self.display()
            self.handle_menu()
    
    def display(self):
        self.clear_screen()
        
        print(theme.primary("=" * 70))
        title = f"Text Editor - {self.current_file or 'Untitled'}"
        if self.modified:
            title += " [Modified]"
        print(theme.bold(theme.accent(title)))
        print(theme.primary("=" * 70))
        print()
        
        if self.content:
            for i, line in enumerate(self.content, 1):
                print(theme.secondary(f"{i:4d} | {line}"))
        else:
            print(theme.secondary("  (empty file)"))
        
        print()
        print(theme.primary("=" * 70))
    
    def handle_menu(self):
        print()
        print(theme.accent("Commands:"))
        print(theme.secondary("  [e]dit  [s]ave  [o]pen  [n]ew  [q]uit"))
        print()
        
        choice = input(theme.accent("Choose: ")).strip().lower()
        
        if choice == 'e' or choice == 'edit':
            self.edit_content()
        elif choice == 's' or choice == 'save':
            self.save_file()
        elif choice == 'o' or choice == 'open':
            filename = input(theme.secondary("Enter filename to open: "))
            self.open_file(filename)
        elif choice == 'n' or choice == 'new':
            if self.modified:
                confirm = input(theme.error("Discard unsaved changes? (yes/no): "))
                if confirm.lower() != 'yes':
                    return
            self.new_file()
        elif choice == 'q' or choice == 'quit':
            if self.modified:
                confirm = input(theme.error("Quit without saving? (yes/no): "))
                if confirm.lower() == 'yes':
                    self.running = False
            else:
                self.running = False
    
    def edit_content(self):
        self.clear_screen()
        print(theme.primary("=" * 70))
        print(theme.bold(theme.accent("Edit Mode")))
        print(theme.primary("=" * 70))
        print()
        print(theme.secondary("Enter text line by line. Type '!done' on a new line to finish."))
        print(theme.secondary("Type '!clear' to clear all content."))
        print()
        print(theme.primary("-" * 70))
        
        new_content = []
        
        while True:
            try:
                line = input()
                
                if line == '!done':
                    break
                elif line == '!clear':
                    new_content = []
                    print(theme.success("Content cleared"))
                else:
                    new_content.append(line)
            
            except EOFError:
                break
        
        self.content = new_content
        self.modified = True
    
    def save_file(self):
        if not self.current_file:
            filename = input(theme.secondary("Enter filename to save: "))
            if not filename:
                print(theme.error("Save cancelled - no filename provided"))
                input(theme.secondary("Press Enter to continue..."))
                return
            self.current_file = filename
        
        try:
            file_path = Path(self.current_file)
            
            if not file_path.is_absolute():
                file_path = Path.home() / file_path
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(self.content))
            
            self.modified = False
            print(theme.success(f"File saved: {self.current_file}"))
            input(theme.secondary("Press Enter to continue..."))
        
        except Exception as e:
            print(theme.error(f"Error saving file: {e}"))
            input(theme.secondary("Press Enter to continue..."))
    
    def open_file(self, filename):
        try:
            file_path = Path(filename)
            
            if not file_path.is_absolute():
                file_path = Path.home() / file_path
            
            if not file_path.exists():
                print(theme.error(f"File not found: {filename}"))
                input(theme.secondary("Press Enter to continue..."))
                return
            
            with open(file_path, 'r', encoding='utf-8') as f:
                self.content = f.read().splitlines()
            
            self.current_file = str(file_path)
            self.modified = False
            print(theme.success(f"File opened: {filename}"))
        
        except Exception as e:
            print(theme.error(f"Error opening file: {e}"))
            input(theme.secondary("Press Enter to continue..."))
    
    def new_file(self):
        self.current_file = None
        self.content = []
        self.modified = False
