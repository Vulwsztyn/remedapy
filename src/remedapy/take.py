from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def take(it: Iterable[T], n: int, /) -> Iterable[T]: ...


@overload
def take(n: int, /) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def take(it: Iterable[T], n: int, /) -> Iterable[T]:
    for i, x in enumerate(it):
        if i >= n:
            break
        yield x
