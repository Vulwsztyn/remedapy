from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def splice(items: Iterable[T], start: int, delete_count: int, replacement: Iterable[T], /) -> Iterable[T]: ...


@overload
def splice(start: int, delete_count: int, replacement: Iterable[T], /) -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def splice(items: Iterable[T], start: int, delete_count: int, replacement: Iterable[T], /) -> Iterable[T]:
    iterable = iter(items)
    i = 0
    while i < start:
        yield next(iterable)
        i += 1
    yield from replacement
    for _ in range(delete_count):
        next(iterable)
    yield from iterable
