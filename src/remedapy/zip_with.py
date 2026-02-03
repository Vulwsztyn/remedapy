from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last2

T = TypeVar('T')
U = TypeVar('U')
V = TypeVar('V')


@overload
def zip_with(first: Iterable[T], second: Iterable[U], fn: Callable[[T, U], V], /) -> Iterable[V]: ...


@overload
def zip_with(second: Iterable[U], fn: Callable[[T, U], V], /) -> Callable[[Iterable[T]], Iterable[tuple[T, U]]]: ...
@overload
def zip_with(fn: Callable[[T, U], V], /) -> Callable[[Iterable[T], Iterable[U]], Iterable[tuple[T, U]]]: ...


@make_data_last2
def zip_with(first: Iterable[T], second: Iterable[U], fn: Callable[[T, U], V], /) -> Iterable[V]:
    for i, j in zip(first, second, strict=False):
        yield fn(i, j)
