from collections.abc import Iterable, Sequence

from rich.table import Table
from rich.text import Text


def table(
    headings: Sequence[str],
    rows: Iterable[Sequence[str]],
    /,
    *,
    title: str | None = None,
) -> Table:
    """Make a Rich table from literal headings and cells."""
    result = Table(
        title=Text(title) if title is not None else None, header_style="bold cyan"
    )
    for heading in headings:
        label = Text(heading)
        result.add_column(label)
    for row in rows:
        result.add_row(*(Text(cell) for cell in row))
    return result
