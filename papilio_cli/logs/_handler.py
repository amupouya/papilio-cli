from rich.console import Console
from rich.logging import RichHandler

from ..terminal._theme import TERMINAL_THEME


def log_handler(
    *,
    console: Console | None = None,
    level: int | str = "NOTSET",
    show_time: bool = True,
    show_path: bool = False,
) -> RichHandler:
    """Make a terminal handler without attaching it to any logger."""
    if console is None:
        console = Console(stderr=True, theme=TERMINAL_THEME)
    return RichHandler(
        console=console,
        level=level,
        show_time=show_time,
        show_path=show_path,
        rich_tracebacks=True,
        tracebacks_show_locals=False,
        markup=False,
    )
