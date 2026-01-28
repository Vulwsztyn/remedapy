from collections.abc import Callable
from typing import TypeVar, overload

TNum = TypeVar('TNum', int, float)


@overload
def subtract(a: int, /) -> Callable[[TNum], TNum]: ...


@overload
def subtract(a: float, /) -> Callable[[int | float], float]: ...


@overload
def subtract(a: int, b: TNum, /) -> TNum: ...


@overload
def subtract(a: TNum, b: int, /) -> TNum: ...
# rename to value, subtractend
def subtract(
    a: int | float,
    b: int | float | None = None,
    /,
) -> int | float | Callable[[int | float], int | float] | Callable[[TNum], TNum]:
    if b is None:
        return lambda x: x - a
    return a - b
