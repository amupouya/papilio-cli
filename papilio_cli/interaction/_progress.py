from rich.console import Console
from rich.progress import Progress


def progress(*, console: Console | None = None, transient: bool = False) -> Progress:
    """Make a progress display without taking over stdout or stderr."""
    if console is None:
        console = Console(stderr=True)
    return Progress(
        console=console,
        transient=transient,
        disable=not console.is_terminal or console.is_dumb_terminal,
        redirect_stdout=False,
        redirect_stderr=False,
    )
