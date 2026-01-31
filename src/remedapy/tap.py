from collections.abc import Callable
from typing import Any, TypeVar, cast, overload

T = TypeVar('T')


@overload
def tap(fn: Callable[[T], Any], /) -> Callable[[T], T]: ...


@overload
def tap(value: T, fn: Callable[[T], Any], /) -> T: ...


def tap(value: T | Callable[[T], Any], fn: Callable[[T], Any] | None = None, /) -> T | Callable[[T], T]:
    if fn is None:
        return lambda x: tap(x, cast(Callable[[T], Any], value))
    fn(cast(T, value))
    return value
