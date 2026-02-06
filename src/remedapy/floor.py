import math
from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.ceil import NonNegativeInt
from remedapy.decorator import make_data_last

TNum = TypeVar('TNum', int, float)


@overload
def floor(floorend: NonNegativeInt, /) -> Callable[[int | float], int]: ...
@overload
@overload
def floor(floorend: int, /) -> Callable[[TNum], TNum]: ...


@overload
def floor(value: int | float, floorend: NonNegativeInt, /) -> int: ...


@overload
def floor(value: TNum, floorend: int, /) -> TNum: ...


@make_data_last
def floor(
    x: TNum,
    decimals: int,
    /,
) -> TNum:
    factor = 10**decimals
    return math.floor(x * factor) / factor
