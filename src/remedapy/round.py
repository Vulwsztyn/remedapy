from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last
from remedapy.util import NonNegativeInt

TNum = TypeVar('TNum', int, float)

real_round = round


@overload
def round(roundend: NonNegativeInt, /) -> Callable[[int | float], int]: ...


@overload
def round(roundend: int, /) -> Callable[[TNum], TNum]: ...


@overload
def round(value: int | float, roundend: NonNegativeInt, /) -> int: ...


@overload
def round(value: TNum, roundend: int, /) -> TNum: ...


@make_data_last
def round(
    x: TNum,
    decimals: int,
    /,
) -> TNum:
    return real_round(x, decimals)  # pyright: ignore[reportReturnType]
