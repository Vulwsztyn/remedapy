from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def find_index(data: Iterable[T], predicate: Callable[[T], bool], /) -> int: ...


@overload
def find_index(predicate: Callable[[T], bool], /) -> Callable[[Iterable[T]], int]: ...


# TODO: here and in find_last_index: default?
@make_data_last
def find_index(data: Iterable[T], predicate: Callable[[T], bool], /):
    for i, item in enumerate(data):
        if predicate(item):
            return i
    return -1
