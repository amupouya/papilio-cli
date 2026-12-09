from io import StringIO

import pytest
from pyfiglet import Figlet
from rich.console import Console

from papilio_cli import show_banner


@pytest.fixture(autouse=True)
def terminal_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TERM", "xterm-256color")
    monkeypatch.delenv("NO_COLOR", raising=False)


def test_tasks_banner_shows_the_projects_own_role_and_details() -> None:
    stream = StringIO()
    console = Console(file=stream, width=80, force_terminal=True, no_color=True)

    show_banner(
        "papilio-tasks",
        subtitle="Starting the Taskiq worker",
        details={"Entry point": "app.tasks:broker", "Queue": "orders [priority]"},
        console=console,
    )

    output = stream.getvalue()
    figlet = Figlet(font="standard", width=64)
    expected = figlet.renderText("TASKS").rstrip().splitlines()
    assert all(line.strip() in output for line in expected)
    assert "papilio-tasks" in output
    assert "Starting the Taskiq worker" in output
    assert "app.tasks:broker" in output
    assert "orders [priority]" in output
    assert output.isascii()
    assert "\x1b" not in output
    assert max(map(len, output.splitlines())) <= 80


def test_api_is_rendered_from_its_own_name() -> None:
    stream = StringIO()
    console = Console(file=stream, width=80, force_terminal=True, no_color=True)

    show_banner("papilio-api", subtitle="Starting the HTTP server", console=console)

    output = stream.getvalue()
    figlet = Figlet(font="standard", width=64)
    assert all(
        line.strip() in output
        for line in figlet.renderText("API").rstrip().splitlines()
    )
    assert "papilio-api" in output
    assert "Starting the HTTP server" in output
    assert "papilio-tasks" not in output


def test_no_color_removes_ansi_and_uses_ascii_border(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NO_COLOR", "1")
    stream = StringIO()
    console = Console(file=stream, width=80, force_terminal=True)

    show_banner("papilio-cli", console=console)

    assert "papilio-cli" in stream.getvalue()
    assert stream.getvalue().isascii()
    assert "\x1b" not in stream.getvalue()


def test_color_uses_ready_rich_styles_on_the_project_wordmark() -> None:
    stream = StringIO()
    console = Console(
        file=stream, width=80, force_terminal=True, color_system="truecolor"
    )

    show_banner("papilio-tasks", console=console)

    output = stream.getvalue()
    assert "papilio-tasks" in output
    assert "38;2;141;171;255" in output
    assert "38;2;101;230;202" in output


def test_compact_terminal_preserves_details() -> None:
    stream = StringIO()
    console = Console(file=stream, width=32, force_terminal=True, no_color=True)

    show_banner(
        "papilio-api",
        subtitle="HTTP server",
        details={"Target": "app:api"},
        console=console,
    )

    assert stream.getvalue() == "papilio-api\nHTTP server\nTarget: app:api\n"


def test_non_ascii_title_is_preserved_in_compact_output() -> None:
    stream = StringIO()
    console = Console(file=stream, width=80, force_terminal=True, no_color=True)
    show_banner("پاپیلیو", subtitle="[worker]", console=console)
    assert stream.getvalue() == "پاپیلیو\n[worker]\n"


def test_noninteractive_console_remains_quiet() -> None:
    stream = StringIO()
    console = Console(file=stream, force_terminal=False)
    show_banner("papilio-api", console=console)
    assert stream.getvalue() == ""
