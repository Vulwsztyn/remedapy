from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def range(end: int, /) -> Callable[[int], Iterable[int]]: ...


@overload
def range(start: int, end: int, /) -> Iterable[int]: ...


@make_data_last
def range(start: int, end: int, /) -> Iterable[int]:
    current = start
    while current < end:
        yield current
        current += 1
