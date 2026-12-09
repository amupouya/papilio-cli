from io import StringIO
from logging import Formatter, Logger, getLogger

import pytest
from rich.console import Console

from papilio_cli import Terminal, log_handler
from papilio_cli.interaction import confirm, progress, prompt, status
from papilio_cli.output import table


def test_machine_output_and_diagnostics_use_independent_streams() -> None:
    out, err = StringIO(), StringIO()
    terminal = Terminal(stdout=out, stderr=err)

    terminal.json({"items": ["سلام", "[pending]"]})
    terminal.message("[warning] is literal", tone="warning")

    assert out.getvalue() == '{"items": ["سلام", "[pending]"]}\n'
    assert err.getvalue() == "WARNING  [warning] is literal\n"


def test_table_prints_literal_columns_and_values() -> None:
    stream = StringIO()
    console = Console(file=stream, width=80)
    view = table(["[target]"], [("[active]",)], title="[Workers]")

    console.print(view)

    assert "[target]" in stream.getvalue()
    assert "[active]" in stream.getvalue()
    assert "[Workers]" in stream.getvalue()


def test_log_handler_keeps_log_fields_and_does_not_configure_root() -> None:
    stream = StringIO()
    console = Console(file=stream, width=80)
    previous = tuple(getLogger().handlers)
    handler = log_handler(console=console, show_time=False)
    handler.setFormatter(Formatter("%(request_id)s %(message)s"))

    logger = Logger("example")
    logger.addHandler(handler)
    logger.warning("Processing [job]", extra={"request_id": "job-01"})
    handler.close()

    assert tuple(getLogger().handlers) == previous
    assert "WARNING" in stream.getvalue()
    assert "job-01 Processing [job]" in stream.getvalue()


def test_unattended_prompts_use_the_default_or_raise() -> None:
    stream = StringIO()
    console = Console(file=stream, force_terminal=False)

    assert confirm("Proceed?", console=console, stream=stream, default=False) is False
    assert prompt("Queue", console=console, stream=stream, default="orders") == "orders"
    with pytest.raises(RuntimeError, match="interactive"):
        prompt("Queue", console=console, stream=stream)
    assert stream.getvalue() == ""


def test_progress_does_not_write_to_noninteractive_output() -> None:
    stream = StringIO()
    console = Console(file=stream, force_terminal=False)

    with progress(console=console) as meter:
        job = meter.add_task("Processing", total=2)
        meter.advance(job, 2)
        assert meter.finished

    with status("Processing", console=console) as spinner:
        assert spinner is None
    assert stream.getvalue() == ""


class _InteractiveInput(StringIO):
    def isatty(self) -> bool:
        return True


def test_prompts_delegate_interactive_input_to_rich(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("TERM", "xterm-256color")
    output = StringIO()
    console = Console(file=output, force_terminal=True, no_color=True)

    assert confirm("Proceed?", console=console, stream=_InteractiveInput("y\n"))
    assert (
        prompt("Queue", console=console, stream=_InteractiveInput("orders\n"))
        == "orders"
    )
    assert "Proceed?" in output.getvalue()
    assert "Queue" in output.getvalue()
