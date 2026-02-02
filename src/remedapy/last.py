from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def last() -> Callable[[Iterable[T]], T | None]: ...


@overload
def last(array: Iterable[T], /) -> T | None: ...


@make_data_last
def last(array: Iterable[T], /) -> T | None:
    x = None
    for i in array:
        x = i
    return x
