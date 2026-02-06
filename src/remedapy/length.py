from collections.abc import Callable, Iterable, Sized
from typing import Any, overload

from remedapy.decorator import make_data_last


@overload
def length() -> Callable[[Iterable[Any]], int]: ...


@overload
def length(array: Iterable[Any], /) -> int: ...


@make_data_last
def length(array: Iterable[Any], /) -> int:
    if isinstance(array, Sized):
        return len(array)
    l = 0
    for _ in array:
        l += 1
    return l
