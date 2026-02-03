from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')


@overload
def unique_by(it: Iterable[T], fn: Callable[[T], U], /) -> Iterable[T]: ...


@overload
def unique_by(fn: Callable[[T], U]) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def unique_by(it: Iterable[T], fn: Callable[[T], U], /) -> Iterable[T]:
    seen = set[U]()
    for x in it:
        key = fn(x)
        if key not in seen:
            seen.add(key)
            yield x
