from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')


@overload
def find_index(data: Iterable[T], predicate: Callable[[T], bool], /, default: U = -1) -> int | U: ...


@overload
def find_index(predicate: Callable[[T], bool], /, default: U = -1) -> Callable[[Iterable[T]], int | U]: ...


# TODO: here and in find_last_index: default?
@make_data_last
def find_index(data: Iterable[T], predicate: Callable[[T], bool], /, default: U = -1) -> int | U:
    for i, item in enumerate(data):
        if predicate(item):
            return i
    return default
