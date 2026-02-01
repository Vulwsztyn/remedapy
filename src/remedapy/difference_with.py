from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last
from .find import find

T = TypeVar('T')
U = TypeVar('U')


@overload
def difference_with(
    data: Iterable[T],
    other: Iterable[U],
    is_equal: Callable[[T, U], bool],
    /,
) -> Iterable[T]: ...


@overload
def difference_with(
    other: Iterable[U],
    is_equal: Callable[[T, U], bool],
    /,
) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def difference_with(
    data: Iterable[T],
    other: Iterable[U],
    is_equal: Callable[[T, U], bool],
    /,
) -> Iterable[T] | Callable[[Iterable[T]], Iterable[T]]:
    other_ = list(other)
    for x in data:
        if (i := find(other_, lambda a, xx=x: is_equal(xx, a))) is not None:
            other_.remove(i)
        else:
            yield x
