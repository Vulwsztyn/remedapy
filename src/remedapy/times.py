from collections.abc import Callable, Iterable
from typing import TypeVar, overload

import remedapy as R

from .decorator import make_data_last

T = TypeVar('T')


@overload
def times(count: int, fn: Callable[[], T], /) -> Iterable[T]: ...


@overload
def times(count: int, fn: Callable[[int], T], /) -> Iterable[T]: ...


@overload
def times(fn: Callable[[], T], /) -> Callable[[int], Iterable[T]]: ...


@overload
def times(fn: Callable[[int], T], /) -> Callable[[int], Iterable[T]]: ...


@make_data_last
def times(count: int, fn: Callable[[], T] | Callable[[int], T], /) -> Iterable[T]:
    apply = R.apply(fn)
    for i in range(count):
        yield apply(i)
