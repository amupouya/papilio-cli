from contextlib import AbstractContextManager, nullcontext

from rich.console import Console
from rich.status import Status
from rich.text import Text


def status(
    message: str,
    /,
    *,
    console: Console | None = None,
) -> AbstractContextManager[Status | None]:
    """Show a native Rich spinner only on interactive terminals."""
    if console is None:
        console = Console(stderr=True)
    if not console.is_terminal or console.is_dumb_terminal:
        return nullcontext()
    label = Text(message)
    return console.status(label, spinner_style="bright_cyan")
