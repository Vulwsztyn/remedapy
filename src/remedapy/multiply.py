from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

TNum = TypeVar('TNum', int, float)


@overload
def multiply(a: int, /) -> Callable[[TNum], TNum]: ...


@overload
def multiply(a: float, /) -> Callable[[int | float], float]: ...


@overload
def multiply(a: int, b: TNum, /) -> TNum: ...


@overload
def multiply(a: TNum, b: int, /) -> TNum: ...


@make_data_last
def multiply(
    a: int | float,
    b: int | float,
    /,
) -> int | float | Callable[[int | float], int | float] | Callable[[TNum], TNum]:
    return a * b
