from importlib.metadata import version
from importlib.resources import files
from os import name
from pathlib import Path
from subprocess import CompletedProcess, run
from sys import executable


def _command(*args: str) -> CompletedProcess[str]:
    script = "papilio-cli.exe" if name == "nt" else "papilio-cli"
    command = Path(executable).with_name(script)
    return run([str(command), *args], capture_output=True, text=True, timeout=10)


def test_installed_preview_respects_redirection() -> None:
    result = _command()

    assert result.returncode == 0
    assert result.stdout == result.stderr == ""


def test_installed_version_has_no_decoration() -> None:
    result = _command("--version")

    assert result.returncode == 0
    assert result.stdout == version("papilio-cli") + "\n"
    assert result.stderr == ""


def test_installed_help_and_bad_arguments() -> None:
    help_result = _command("--help")
    assert help_result.returncode == 0
    assert "Preview the Papilio terminal banner" in help_result.stdout
    assert help_result.stderr == ""

    bad_result = _command("--unknown")
    assert bad_result.returncode == 2
    assert bad_result.stdout == ""
    assert "unrecognized arguments" in bad_result.stderr


def test_package_contains_typing_marker() -> None:
    assert files("papilio_cli").joinpath("py.typed").is_file()


def test_installed_preview_rejects_malformed_startup_details() -> None:
    result = _command("papilio-tasks", "--detail", "unknown")
    assert result.returncode == 2
    assert result.stdout == ""
    assert "--detail requires LABEL=VALUE" in result.stderr
