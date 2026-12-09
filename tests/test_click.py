import pytest


def test_optional_click_theme_works_with_native_commands() -> None:
    pytest.importorskip("rich_click")
    from click.testing import CliRunner
    from rich_click import command, rich_config

    from papilio_cli.commands import click_help

    @command()
    @rich_config(help_config=click_help())
    def worker() -> None:
        print("orders")

    runner = CliRunner()
    help_output = runner.invoke(worker, ["--help"])
    result = runner.invoke(worker)

    assert help_output.exit_code == 0
    assert "--help" in help_output.output
    assert result.exit_code == 0
    assert result.output == "orders\n"


def test_optional_theme_has_an_install_hint(monkeypatch: pytest.MonkeyPatch) -> None:
    from sys import modules

    from papilio_cli.commands import click_help

    monkeypatch.setitem(modules, "rich_click", None)
    with pytest.raises(ModuleNotFoundError, match=r"papilio-cli\[click\]"):
        click_help()
