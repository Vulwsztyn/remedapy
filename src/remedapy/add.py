from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

TNum = TypeVar('TNum', int, float)


@overload
def add(addend: int, /) -> Callable[[TNum], TNum]: ...


@overload
def add(addend: float, /) -> Callable[[int | float], float]: ...


@overload
def add(value: int, addend: TNum, /) -> TNum: ...


@overload
def add(value: TNum, addend: int, /) -> TNum: ...


@make_data_last
def add(
    a: int | float,
    b: int | float,
    /,
) -> int | float:
    return a + b
