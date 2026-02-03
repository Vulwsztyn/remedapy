from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')


@overload
def drop_last(it: Iterable[T], n: int, /) -> list[T]: ...


@overload
def drop_last(n: int, /) -> Callable[[Iterable[T]], list[T]]: ...


@make_data_last
def drop_last(it: Iterable[T], n: int, /) -> list[T]:
    list_ = list(it)
    return list_[:-n]
