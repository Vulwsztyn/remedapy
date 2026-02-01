from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def unique(it: Iterable[T], /) -> Iterable[T]: ...


@overload
def unique() -> Callable[[Iterable[T]], Iterable[T]]: ...


@make_data_last
def unique(it: Iterable[T], /) -> Iterable[T]:
    yield from dict.fromkeys(it)
