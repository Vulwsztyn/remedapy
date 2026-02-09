from collections.abc import Callable
from typing import TypeVar, overload

T = TypeVar('T')


@overload
def negate(fn: Callable[[T], bool], /) -> Callable[[T], bool]: ...


@overload
def negate(data: T, fn: Callable[[T], bool], /) -> bool: ...


@overload
def negate(data: bool, /) -> bool: ...


@overload
def negate() -> Callable[[bool], bool]: ...


def negate(data: T | Callable[[T], bool] | None = None, fn: Callable[[T], bool] | None = None, /):  # pyright: ignore
    if fn is None:
        if data is None:
            return lambda x: not x  # pyright: ignore
        elif isinstance(data, Callable):
            return lambda x: not data(x)  # pyright: ignore
        else:
            return not data
    return not fn(data)  # pyright: ignore
