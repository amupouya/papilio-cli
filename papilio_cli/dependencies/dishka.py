"""Bind async Dishka handlers to synchronous Typer invocation."""

from asyncio import run
from collections.abc import Callable, Mapping
from contextlib import AbstractAsyncContextManager
from contextvars import ContextVar
from functools import wraps
from typing import Any

import typer
from dishka import AsyncContainer
from dishka.integrations.base import wrap_injection

from ..commands._commands import Command, ErrorHandler
from ..terminal import Terminal


def bind(
    func: Command,
    scope: Callable[[], AbstractAsyncContextManager[AsyncContainer]],
    handlers: Mapping[type[Exception], ErrorHandler],
) -> Callable[..., object]:
    """Resolve dependencies only after Typer has parsed the command."""
    current = ContextVar[AsyncContainer]("command_scope")
    injected = wrap_injection(
        func=func,
        container_getter=lambda _args, _kwargs: current.get(),
        is_async=True,
    )

    async def execute(*args: Any, **kwargs: Any) -> object:
        async with scope() as container:
            token = current.set(container)
            try:
                result = await injected(*args, **kwargs)
                return result
            finally:
                current.reset(token)

    @wraps(injected)
    def invoke(*args: Any, **kwargs: Any) -> object:
        try:
            invocation = execute(*args, **kwargs)
            return run(invocation)
        except (typer.Exit, typer.Abort, typer.BadParameter):
            raise
        except tuple(handlers) as exc:
            for cls in type(exc).__mro__:
                if cls in handlers:
                    message = handlers[cls](exc)
                    Terminal().message(message, tone="error")
                    raise typer.Exit(1) from None
            raise

    return invoke
