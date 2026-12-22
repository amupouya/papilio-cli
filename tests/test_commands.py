from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Annotated

import pytest

pytest.importorskip("dishka")
pytest.importorskip("typer")

import typer
from dishka import AsyncContainer, FromDishka, Provider, Scope, make_async_container
from typer.testing import CliRunner

from papilio_cli import Terminal
from papilio_cli.commands import Commands


class Reader:
    async def get(self, item_id: int) -> str:
        if item_id == 0:
            raise KeyError(item_id)
        if item_id < 0:
            raise RuntimeError("unexpected")
        return "sales"


@pytest.fixture
def events() -> list[str]:
    return []


@pytest.fixture
def app(events: list[str]) -> typer.Typer:
    async def reader() -> AsyncGenerator[Reader, None]:
        events.append("open")
        try:
            yield Reader()
        finally:
            events.append("close")

    @asynccontextmanager
    async def scope() -> AsyncGenerator[AsyncContainer, None]:
        events.append("scope")
        provider = Provider(scope=Scope.REQUEST)
        provider.provide(reader)
        async with make_async_container(provider) as container, container() as request:
            yield request

    commands = Commands()

    @commands.command("show")
    async def show_role(
        item_id: int,
        reader: FromDishka[Reader],
        raw: Annotated[bool, typer.Option("--json")] = False,
    ) -> None:
        name = await reader.get(item_id)
        if raw:
            Terminal().json({"name": name})
        else:
            typer.echo(name)

    @commands.error_handler(KeyError)
    def missing(exc: KeyError) -> str:
        assert events[-1] == "close"
        return "role_not_found"

    root = typer.Typer()
    roles = typer.Typer()
    commands.register(roles, scope, error_handlers={LookupError: str})
    root.add_typer(roles, name="roles")
    return root


def test_dependencies_are_hidden_from_help(app: typer.Typer, events: list[str]) -> None:
    result = CliRunner().invoke(app, ["roles", "show", "--help"])
    assert result.exit_code == 0
    assert "item_id" in result.stdout.lower()
    assert "reader" not in result.stdout.lower()
    assert not events


@pytest.mark.parametrize("args", [[], ["bad"]])
def test_bad_input_skips_scope(
    app: typer.Typer, events: list[str], args: list[str]
) -> None:
    result = CliRunner().invoke(app, ["roles", "show", *args])
    assert result.exit_code == 2
    assert result.stderr and not result.stdout
    assert not events


def test_command_opens_one_scope_per_invocation(
    app: typer.Typer, events: list[str]
) -> None:
    runner = CliRunner()
    plain = runner.invoke(app, ["roles", "show", "1"])
    raw = runner.invoke(app, ["roles", "show", "1", "--json"])
    assert plain.exit_code == raw.exit_code == 0
    assert plain.stdout == "sales\n"
    assert raw.stdout == '{"name": "sales"}\n'
    assert not plain.stderr and not raw.stderr
    assert events == ["scope", "open", "close"] * 2


def test_local_error_handler_runs_after_cleanup(app: typer.Typer) -> None:
    result = CliRunner().invoke(app, ["roles", "show", "0"])
    assert result.exit_code == 1
    assert "role_not_found" in result.stderr
    assert not result.stdout


def test_unhandled_error_propagates_after_cleanup(
    app: typer.Typer, events: list[str]
) -> None:
    result = CliRunner().invoke(app, ["roles", "show", "--", "-1"])
    assert isinstance(result.exception, RuntimeError)
    assert events == ["scope", "open", "close"]


def test_project_error_handler_and_fresh_groups() -> None:
    commands = Commands()

    @commands.command()
    async def find_role() -> None:
        raise KeyError("private details")

    @asynccontextmanager
    async def scope() -> AsyncGenerator[AsyncContainer, None]:
        async with make_async_container() as container:
            yield container

    for message in ("first", "second"):

        def handle(_: LookupError) -> str:
            return message

        group = typer.Typer()
        commands.register(group, scope, error_handlers={LookupError: handle})
        root = typer.Typer()
        root.add_typer(group, name="roles")
        result = CliRunner().invoke(root, ["roles", "find-role"])
        assert result.exit_code == 1
        assert message in result.stderr
        assert "private details" not in result.stderr


def test_duplicate_name_is_rejected() -> None:
    commands = Commands()

    @commands.command()
    async def create_root() -> None:
        pass

    with pytest.raises(ValueError, match="create-root"):
        commands.command("create-root")(create_root)
