from rich.theme import Theme

TERMINAL_THEME = Theme(
    {
        "logging.level.debug": "bright_blue",
        "logging.level.info": "bright_cyan",
        "logging.level.warning": "yellow",
        "logging.level.error": "bold red",
        "logging.level.critical": "bold bright_magenta",
    }
)
