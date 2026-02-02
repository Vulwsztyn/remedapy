from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def drop_while(it: Iterable[T], n: Callable[[T], bool], /) -> Iterable[T]: ...


@overload
def drop_while(n: Callable[[T], bool], /) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def drop_while(it: Iterable[T], fn: Callable[[T], bool], /) -> Iterable[T]:
    iterable = iter(it)
    for x in iterable:
        if fn(x):
            continue
        else:
            yield x
            break
    yield from iterable
