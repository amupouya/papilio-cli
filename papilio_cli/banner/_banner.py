from collections.abc import Mapping

from pyfiglet import Figlet
from rich import box
from rich.console import Console, Group, RenderableType
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

_PALETTE = ("#8DABFF", "#80BEFF", "#74D0F9", "#6AE0E7", "#65E6CA")
_ACCENT = "#65E6CA"


def _wordmark(title: str, width: int, *, color: bool) -> Text | None:
    name = title.removeprefix("papilio-")
    if not name or not name.isascii() or not name.isprintable() or len(name) > width:
        return None

    for font in ("standard", "small"):
        figlet = Figlet(font=font, width=width)
        uppercase = name.upper()
        lines = figlet.renderText(uppercase).rstrip().splitlines()
        if not lines or len(lines) > figlet.Font.height:
            continue
        mark = Text()
        for index, line in enumerate(lines):
            if index:
                mark.append("\n")
            style = _PALETTE[min(index, len(_PALETTE) - 1)] if color else ""
            trimmed = line.rstrip()
            mark.append(trimmed, style=style)
        return mark if mark.plain.strip() else None
    return None


def show_banner(
    title: str,
    /,
    *,
    subtitle: str | None = None,
    details: Mapping[str, str] | None = None,
    console: Console | None = None,
) -> None:
    """Render a project's identity and startup details on an interactive console."""
    if console is None:
        console = Console(stderr=True)
    if not console.is_terminal:
        return

    width = min(console.width, 72)
    color = not console.no_color and not console.is_dumb_terminal
    art = _wordmark(title, width - 8, color=color) if width >= 46 else None
    if art is None or console.is_dumb_terminal:
        heading = Text(title)
        if subtitle:
            heading.append(f"\n{subtitle}")
        if details:
            for label, value in details.items():
                heading.append(f"\n{label}: {value}")
        console.print(heading)
        return

    body: list[RenderableType] = [art]
    if subtitle:
        style = "bold" if color else ""
        body.extend((Text(), Text(subtitle, style=style)))
    if details:
        fields = Table.grid(padding=(0, 3))
        field_style = "#91A7C3" if color else ""
        for label, value in details.items():
            content = Text(label, style=field_style)
            field_value = Text(value)
            fields.add_row(content, field_value)
        body.extend((Text(), fields))

    tag = Text(f" {title} ", style=f"bold black on {_ACCENT}" if color else "")
    group = Group(*body)
    panel = Panel.fit(
        group,
        title=tag,
        title_align="left",
        border_style="#56799A" if color else "",
        style="#E6EDF7 on #121E2E" if color else "",
        box=box.ROUNDED if color and (not console.options.ascii_only) else box.ASCII,
        padding=(1, 3),
    )
    console.print(panel, width=width)
