import sys
from typing import TextIO

from rich.console import Console
from rich.prompt import Confirm, Prompt
from rich.text import Text


def _terminal(
    console: Console | None, stream: TextIO | None, has_default: bool
) -> tuple[Console, TextIO] | None:
    console = console if console is not None else Console(stderr=True)
    stream = stream if stream is not None else sys.stdin
    if (
        console.is_terminal
        and not console.is_dumb_terminal
        and stream is not None
        and stream.isatty()
    ):
        return console, stream
    if has_default:
        return None
    raise RuntimeError("Cannot prompt without an interactive terminal or a default.")


def confirm(
    message: str,
    /,
    *,
    default: bool | None = None,
    console: Console | None = None,
    stream: TextIO | None = None,
) -> bool:
    """Ask with Rich, or return the explicit default when unattended."""
    terminal = _terminal(console, stream, default is not None)
    if terminal is None:
        assert default is not None
        return default

    target, stdin = terminal
    prompt = Text(message)
    question = Confirm(prompt, console=target)
    if default is None:
        return question(stream=stdin)
    return question(stream=stdin, default=default)


def prompt(
    message: str,
    /,
    *,
    default: str | None = None,
    password: bool = False,
    console: Console | None = None,
    stream: TextIO | None = None,
) -> str:
    """Read text with Rich, or return the explicit default when unattended."""
    terminal = _terminal(console, stream, default is not None)
    if terminal is None:
        assert default is not None
        return default

    target, stdin = terminal
    label = Text(message)
    question = Prompt(
        label, console=target, password=password, show_default=not password
    )
    if default is None:
        return question(stream=stdin)
    return question(stream=stdin, default=default)
