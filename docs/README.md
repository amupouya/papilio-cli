# Papilio CLI toolkit

A project owns its commands, exit codes, logger setup, and launch lifecycle.
Papilio CLI supplies the terminal presentation. Importing it does not install
handlers, start the console, or load a command framework.

## Show what's starting

```python
from papilio_cli import Terminal, show_banner

terminal = Terminal()
show_banner(
    "papilio-tasks",
    subtitle="Starting the Taskiq worker",
    details={"Entry point": "app.tasks:broker", "Queue": "orders"},
    console=terminal.err,
)
```

The title identifies the project and supplies its FIGlet wordmark. The caller
provides the role and any details in display order. These are treated as
literal text. The banner honours `NO_COLOR`, uses a compact text layout on
narrow terminals, and is omitted when stderr is redirected.

Preview layouts without starting a service.

```bash
papilio-cli papilio-tasks --subtitle "Starting the Taskiq worker" \
  --detail "Entry point=app.tasks:broker" --detail "Queue=orders"
papilio-cli papilio-api --subtitle "Starting the HTTP server" \
  --detail "Runtime=FastAPI / Uvicorn"
```

## Results and diagnostics

```python
from papilio_cli import Terminal
from papilio_cli.output import table

terminal = Terminal()
terminal.out.print(table(["Queue", "Pending"], [("orders", "12")]))
terminal.message("Worker connected", tone="success")
```

Use `terminal.json(value)` instead of the table when a command requests
machine output. JSON goes to stdout without markup, wrapping, or color.
Diagnostics go to stderr. Both consoles are native Rich consoles, so a
command can print a tree, Markdown, syntax, a table it configured itself,
or any other Rich renderable without a new wrapper.

## Native logs

```python
from logging import Formatter
from papilio_cli import Terminal, log_handler

terminal = Terminal()
handler = log_handler(console=terminal.err, show_time=False)
handler.setFormatter(Formatter("%(message)s"))
# Attach the handler in the project's native logging setup.
```

The factory returns a Rich handler. It does not install it or change the
root logger. A project can keep its own logger, record fields, filters,
formatter, and setup and teardown. Rich outputs exceptions without dumping
locals and treats log message markup as literal by default.

## Operator interaction

```python
from papilio_cli import Terminal
from papilio_cli.interaction import confirm, progress, prompt, status

terminal = Terminal()
queue = prompt("Queue", default="orders", console=terminal.err)
if confirm(f"Inspect {queue}?", default=False, console=terminal.err):
    with status("Connecting", console=terminal.err):
        pass
    with progress(console=terminal.err) as meter:
        job = meter.add_task("Reading jobs", total=2)
        meter.advance(job, 2)
```

An unattended prompt uses its explicit default or raises if there is none.
Progress and status are quiet when redirected and do not replace process
stdout or stderr. Use the same stderr console for diagnostics above an
active Rich display.

## Style Click help (optional)

Install the `click` extra to configure a native Rich Click command.

```python
from rich_click import command, rich_config

from papilio_cli.commands import click_help


@command()
@rich_config(help_config=click_help())
def worker() -> None:
    """Start this app's worker."""
```

The theme applies to the command using it. It does not change global help
or intercept options, completion, groups, or exit handling. Apps using
Typer, argparse, or a framework CLI can use the presentation tools directly.

## Async commands

Install `python -m pip install 'papilio-cli[dishka]'`. A project supplies an
async context manager that yields a Dishka container per invocation.
The same declarations can be registered on separate Typer groups.

```python
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

import typer
from dishka import AsyncContainer, FromDishka, Provider, Scope, make_async_container

from papilio_cli.commands import Commands

cli = Commands()


class Catalog:
    def name(self, item_id: int) -> str:
        return {1: "Gold"}[item_id]


@cli.command()
async def show(item_id: int, catalog: FromDishka[Catalog]) -> None:
    typer.echo(catalog.name(item_id))


@cli.error_handler(KeyError)
def missing(exc: KeyError) -> str:
    return "item_not_found"


@asynccontextmanager
async def scope() -> AsyncGenerator[AsyncContainer, None]:
    provider = Provider(scope=Scope.REQUEST)
    provider.provide(Catalog)
    async with make_async_container(provider) as app, app() as request:
        yield request


root = typer.Typer()
items = typer.Typer()
cli.register(items, scope)
root.add_typer(items, name="items")

if __name__ == "__main__":
    root()
```

Save as `example.py`. Run `python example.py items show 1` to print `Gold`.
With ID 2, the command prints `item_not_found` on stderr and exits with 1.
Typer handles help and usage errors before entering the scope. A missing
argument exits with 2. Injected services are hidden from help.

Use `@cli.command("lookup")` for an explicit name. Otherwise underscores become
hyphens. Register each group once. For project defaults pass an exception-to-
formatter mapping as `error_handlers=` to `register`. A group handler overrides
the same type. The closest matching exception class wins. Formatters are
synchronous and run after cleanup. Unhandled exceptions propagate.

The command entrypoint owns its asyncio loop. In async code, await the
original function with explicit dependencies. Keep synchronous commands on
the native Typer group.
