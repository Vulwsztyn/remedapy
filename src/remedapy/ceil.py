import math
from collections.abc import Callable
from typing import Literal, TypeVar, overload

from remedapy.decorator import make_data_last

TNum = TypeVar('TNum', int, float)

NonNegativeInt = Literal[0, -1, -2, -3, -4, -5, -6, -7, -8, -9, -10]


@overload
def ceil(ceilend: NonNegativeInt, /) -> Callable[[int | float], int]: ...
@overload
@overload
def ceil(ceilend: int, /) -> Callable[[TNum], TNum]: ...


@overload
def ceil(value: int | float, ceilend: NonNegativeInt, /) -> int: ...


@overload
def ceil(value: TNum, ceilend: int, /) -> TNum: ...


@make_data_last
def ceil(
    x: TNum,
    decimals: int,
    /,
) -> TNum:
    factor = 10**decimals
    return math.ceil(x * factor) / factor
