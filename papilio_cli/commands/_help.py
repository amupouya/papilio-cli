from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from rich_click import RichHelpConfiguration


def click_help() -> RichHelpConfiguration:
    """Supply Papilio's colors without changing Rich Click's global defaults."""
    try:
        from rich_click import RichHelpConfiguration
    except ModuleNotFoundError as error:
        if error.name != "rich_click":
            raise
        raise ModuleNotFoundError(
            "Install papilio-cli[click] to use the Rich Click theme.",
            name=error.name,
        ) from error

    return RichHelpConfiguration(
        style_option="bold bright_cyan",
        style_command="bold bright_cyan",
        style_switch="bright_blue",
        style_metavar="yellow",
        style_options_panel_border="bright_blue",
        style_commands_panel_border="bright_blue",
    )
