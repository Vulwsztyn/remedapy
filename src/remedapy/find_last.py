from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def find_last(data: Iterable[T], predicate: Callable[[T], bool], /) -> T | None: ...


@overload
def find_last(predicate: Callable[[T], bool], /) -> Callable[[Iterable[T]], T | None]: ...


@make_data_last
def find_last(first: Iterable[T], predicate: Callable[[T], bool], /):
    result: T | None = None
    for item in first:
        if predicate(item):
            result = item
    return result
