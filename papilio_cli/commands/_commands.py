from __future__ import annotations

from collections.abc import Callable, Coroutine, Mapping
from inspect import iscoroutinefunction
from typing import TYPE_CHECKING, Any, TypeVar

if TYPE_CHECKING:
    from contextlib import AbstractAsyncContextManager

    from dishka import AsyncContainer
    from typer import Typer

Command = Callable[..., Coroutine[Any, Any, object]]
_CommandT = TypeVar("_CommandT", bound=Command)
_Error = TypeVar("_Error", bound=Exception)
ErrorHandler = Callable[..., str]


class Commands:
    """Declare async commands once and register them on fresh Typer groups."""

    def __init__(self) -> None:
        self._commands: dict[str, Command] = {}
        self._handlers: dict[type[Exception], ErrorHandler] = {}

    def command(self, name: str | None = None) -> Callable[[_CommandT], _CommandT]:
        """Register an async handler, preserving its original callable."""

        def register(func: _CommandT) -> _CommandT:
            if not iscoroutinefunction(func):
                raise TypeError("Commands requires an async function.")
            key = name or func.__name__.replace("_", "-")
            if key in self._commands:
                raise ValueError(f"Duplicate command: {key}")
            self._commands[key] = func
            return func

        return register

    def error_handler(
        self, error: type[_Error]
    ) -> Callable[[Callable[[_Error], str]], Callable[[_Error], str]]:
        """Format an expected exception for stderr after the scope closes."""

        def register(handler: Callable[[_Error], str]) -> Callable[[_Error], str]:
            self._handlers[error] = handler
            return handler

        return register

    def register(
        self,
        group: Typer,
        scope: Callable[[], AbstractAsyncContextManager[AsyncContainer]],
        *,
        error_handlers: Mapping[type[Exception], ErrorHandler] | None = None,
    ) -> None:
        """Attach handlers to a Typer group using the caller's command scope."""
        try:
            from ..dependencies.dishka import bind
        except ModuleNotFoundError as exc:
            if exc.name not in {"dishka", "typer"}:
                raise
            raise ModuleNotFoundError(
                "Install papilio-cli[dishka] to register async commands.",
                name=exc.name,
            ) from exc

        handlers = dict(error_handlers or {})
        handlers.update(self._handlers)
        for name, func in self._commands.items():
            callback = bind(func, scope, handlers)
            group.command(name)(callback)
