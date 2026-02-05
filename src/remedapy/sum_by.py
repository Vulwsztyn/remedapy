from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')
TNum = TypeVar('TNum', int, float)


@overload
def sum_by(data: Iterable[T], fn: Callable[[T], TNum], /) -> TNum: ...


@overload
def sum_by(fn: Callable[[T], TNum], /) -> Callable[[Iterable[T]], TNum]: ...


@make_data_last
def sum_by(data: Iterable[T], fn: Callable[[T], TNum], /) -> TNum:
    sum_ = 0
    for item in data:
        sum_ += fn(item)
    return sum_
