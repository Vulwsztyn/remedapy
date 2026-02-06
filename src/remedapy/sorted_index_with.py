from collections.abc import Callable, Sequence
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def sorted_index_with(data: Sequence[T], predicate: Callable[[T], bool], /) -> int: ...


@overload
def sorted_index_with(predicate: Callable[[T], bool], /) -> Callable[[Sequence[T]], int]: ...


def sorted_index_with_binary_search(data: Sequence[T], predicate: Callable[[T], bool], start: int, end: int, /) -> int:
    if start == end:
        return start
    mid = (start + end) // 2
    if predicate(data[mid]):
        return sorted_index_with_binary_search(data, predicate, mid + 1, end)
    return sorted_index_with_binary_search(data, predicate, start, mid)


@make_data_last
def sorted_index_with(data: Sequence[T], predicate: Callable[[T], bool], /) -> int:
    return sorted_index_with_binary_search(data, predicate, 0, len(data))
