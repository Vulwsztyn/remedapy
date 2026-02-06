import math
from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last
from remedapy.util import NonNegativeInt

TNum = TypeVar('TNum', int, float)


@overload
def ceil(ceilend: NonNegativeInt, /) -> Callable[[int | float], int]: ...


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
