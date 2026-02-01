from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def find(data: Iterable[T], predicate: Callable[[T], bool], /) -> T | None: ...


@overload
def find(predicate: Callable[[T], bool], /) -> Callable[[Iterable[T]], T | None]: ...


@make_data_last
def find(first: Iterable[T], predicate: Callable[[T], bool], /):
    for item in first:
        if predicate(item):
            return item
    return None
