import math
from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.ceil import NonPositiveInt
from remedapy.decorator import make_data_last

TNum = TypeVar('TNum', int, float)


@overload
def floor(floorend: NonPositiveInt, /) -> Callable[[int | float], int]: ...
@overload
@overload
def floor(floorend: int, /) -> Callable[[TNum], TNum]: ...


@overload
def floor(value: int | float, floorend: NonPositiveInt, /) -> int: ...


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
