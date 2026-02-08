from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

real_sum = sum
T = TypeVar('T')
U = TypeVar('U')
TNum = TypeVar('TNum', int, float)


@overload
def sum(data: Iterable[TNum], /) -> TNum: ...


@overload
def sum() -> Callable[[Iterable[TNum]], TNum]: ...


@make_data_last
def sum(data: Iterable[TNum], /) -> TNum:
    return real_sum(data)  # pyright: ignore[reportReturnType]
