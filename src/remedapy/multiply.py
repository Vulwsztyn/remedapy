from collections.abc import Callable
from typing import TypeVar, overload

TNum = TypeVar('TNum', int, float)
T = TypeVar('T')
R = TypeVar('R')


@overload
def multiply(a: int, /) -> Callable[[TNum], TNum]: ...


@overload
def multiply(a: float, /) -> Callable[[int | float], float]: ...


@overload
def multiply(a: int, b: TNum, /) -> TNum: ...


@overload
def multiply(a: TNum, b: int, /) -> TNum: ...
# rename to value, multiplyend
def multiply(
    a: int | float,
    b: int | float | None = None,
    /,
) -> int | float | Callable[[int | float], int | float] | Callable[[TNum], TNum]:
    if b is None:
        return lambda b: a * b
    return a * b
