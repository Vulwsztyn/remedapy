from collections.abc import Callable, Iterable, Sized
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def length() -> Callable[[Iterable[T]], int]: ...


@overload
def length(array: Iterable[T], /) -> int: ...


@make_data_last
def length(array: Iterable[T], /) -> int:
    if isinstance(array, Sized):
        return len(array)
    l = 0
    for _ in array:
        l += 1
    return l
