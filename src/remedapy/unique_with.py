from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def unique_with(it: Iterable[T], fn: Callable[[T, T], bool], /) -> Iterable[T]: ...


@overload
def unique_with(fn: Callable[[T, T], bool]) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def unique_with(it: Iterable[T], fn: Callable[[T, T], bool], /) -> Iterable[T]:
    returned: list[T] = []
    for x in it:
        if not any(fn(x, y) for y in returned):
            yield x
            returned.append(x)
