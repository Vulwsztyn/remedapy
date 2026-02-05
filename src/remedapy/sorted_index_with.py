from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def sorted_index_with(data: Iterable['T'], predicate: Callable[[T], bool], /) -> int: ...


@overload
def sorted_index_with(predicate: Callable[[T], bool], /) -> Callable[[Iterable['T']], int]: ...


@make_data_last
def sorted_index_with(data: Iterable['T'], predicate: Callable[[T], bool], /) -> int:
    # TODO: use bisect
    last_i = -1
    for i, v in enumerate(data):
        if not predicate(v):
            return i
        last_i = i
    return last_i
