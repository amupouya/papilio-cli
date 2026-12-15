from json import dumps
from typing import IO, Literal

from rich.console import Console
from rich.text import Text

from ._theme import TERMINAL_THEME

Tone = Literal["info", "success", "warning", "error"]
_STYLES: dict[Tone, str] = {
    "info": "bright_blue",
    "success": "green",
    "warning": "yellow",
    "error": "red",
}


class Terminal:
    """Own a pair of Rich consoles without changing process-wide settings."""

    def __init__(
        self, *, stdout: IO[str] | None = None, stderr: IO[str] | None = None
    ) -> None:
        self.out = Console(file=stdout, theme=TERMINAL_THEME)
        self.err = Console(file=stderr, stderr=True, theme=TERMINAL_THEME)

    def json(self, value: object, /) -> None:
        """Write one undecorated JSON value to stdout."""
        line = dumps(value, ensure_ascii=False, allow_nan=False)
        self.out.file.write(line + "\n")

    def message(self, message: str, /, *, tone: Tone = "info") -> None:
        """Write a literal, labelled diagnostic to stderr."""
        style = _STYLES[tone] if not self.err.no_color else ""
        title = tone.upper()
        label = Text(title, style=style)
        label.append("  ")
        label.append(message)
        self.err.print(label)
