from system.config import config_manager


class Theme:
    COLORS = {
        "black": "\033[30m",
        "red": "\033[31m",
        "green": "\033[32m",
        "yellow": "\033[33m",
        "blue": "\033[34m",
        "magenta": "\033[35m",
        "cyan": "\033[36m",
        "white": "\033[37m",
        "bright_black": "\033[90m",
        "bright_red": "\033[91m",
        "bright_green": "\033[92m",
        "bright_yellow": "\033[93m",
        "bright_blue": "\033[94m",
        "bright_magenta": "\033[95m",
        "bright_cyan": "\033[96m",
        "bright_white": "\033[97m",
        "reset": "\033[0m",
        "bold": "\033[1m",
        "underline": "\033[4m",
    }
    
    THEMES = {
        "dark": {
            "primary": "bright_cyan",
            "secondary": "white",
            "accent": "bright_yellow",
            "background": "black",
            "error": "bright_red",
            "success": "bright_green"
        },
        "light": {
            "primary": "blue",
            "secondary": "black",
            "accent": "magenta",
            "background": "white",
            "error": "red",
            "success": "green"
        },
        "matrix": {
            "primary": "bright_green",
            "secondary": "green",
            "accent": "bright_white",
            "background": "black",
            "error": "bright_red",
            "success": "bright_green"
        },
        "ocean": {
            "primary": "bright_blue",
            "secondary": "cyan",
            "accent": "bright_cyan",
            "background": "blue",
            "error": "bright_red",
            "success": "bright_green"
        }
    }
    
    def __init__(self):
        self.current_theme = config_manager.get("theme", "dark")
        self.colors = self._load_theme_colors()
    
    def _load_theme_colors(self):
        theme_data = self.THEMES.get(self.current_theme, self.THEMES["dark"])
        return {
            key: self.COLORS.get(color, self.COLORS["white"])
            for key, color in theme_data.items()
        }
    
    def set_theme(self, theme_name):
        if theme_name in self.THEMES:
            self.current_theme = theme_name
            config_manager.set("theme", theme_name)
            self.colors = self._load_theme_colors()
            return True
        return False
    
    def colorize(self, text, color_type="secondary"):
        color = self.colors.get(color_type, self.COLORS["white"])
        reset = self.COLORS["reset"]
        return f"{color}{text}{reset}"
    
    def primary(self, text):
        return self.colorize(text, "primary")
    
    def secondary(self, text):
        return self.colorize(text, "secondary")
    
    def accent(self, text):
        return self.colorize(text, "accent")
    
    def error(self, text):
        return self.colorize(text, "error")
    
    def success(self, text):
        return self.colorize(text, "success")
    
    def bold(self, text):
        return f"{self.COLORS['bold']}{text}{self.COLORS['reset']}"
    
    def underline(self, text):
        return f"{self.COLORS['underline']}{text}{self.COLORS['reset']}"
    
    def get_available_themes(self):
        return list(self.THEMES.keys())


theme = Theme()
