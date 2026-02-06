from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')
TNum = TypeVar('TNum', int, float)


@overload
def mean_by(data: Iterable[T], fn: Callable[[T], float | int], /) -> float: ...


@overload
def mean_by(fn: Callable[[T], float | int], /) -> Callable[[Iterable[T]], float]: ...


@make_data_last
def mean_by(data: Iterable[T], fn: Callable[[T], float | int], /) -> float:
    sum_ = 0
    len_ = 0
    for item in data:
        sum_ += fn(item)
        len_ += 1
    return sum_ / len_ if len_ > 0 else 0
