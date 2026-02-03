from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def find_last_index(data: Iterable[T], predicate: Callable[[T], bool], /) -> int: ...


@overload
def find_last_index(predicate: Callable[[T], bool], /) -> Callable[[Iterable[T]], int]: ...


@make_data_last
def find_last_index(data: Iterable[T], predicate: Callable[[T], bool], /):
    result = -1
    for i, item in enumerate(data):
        if predicate(item):
            result = i
    return result
