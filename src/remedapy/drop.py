from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def drop(it: Iterable[T], n: int, /) -> Iterable[T]: ...


@overload
def drop(n: int, /) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def drop(it: Iterable[T], n: int, /) -> Iterable[T]:
    for i, x in enumerate(it):
        if i < n:
            continue
        yield x
