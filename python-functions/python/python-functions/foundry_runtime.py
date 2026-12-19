"""Foundry Python Functions runtime imports with a public-CI fallback.

Inside Foundry, `functions.api` provides `@function`, `Integer`, and `Double`.
That package is private to the Foundry runtime, so local development and public
GitHub CI use the aliases below.

TODO(verify): Foundry still registers functions that import `@function` through
this shim when `functions.api` is available, and still registers them when a
future local stub is used.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import TypeAlias, TypeVar

_F = TypeVar("_F", bound=Callable[..., object])

try:
    from functions.api import Double as Double
    from functions.api import Integer as Integer
    from functions.api import function as function
except ImportError:
    Integer: TypeAlias = int
    Double: TypeAlias = float

    def function(fn: _F) -> _F:
        """No-op stand-in for Foundry's `@function` decorator."""
        return fn


__all__ = ["Double", "Integer", "function"]
