from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last
from .find_last_index import find_last_index

T = TypeVar('T')


@overload
def take_last_while(it: Iterable[T], n: Callable[[T], bool], /) -> list[T]: ...


@overload
def take_last_while(n: Callable[[T], bool], /) -> Callable[[Iterable[T]], list[T]]: ...


@make_data_last
def take_last_while(it: Iterable[T], fn: Callable[[T], bool], /) -> list[T]:
    list_ = list(it)
    index = find_last_index(list_, lambda x: not fn(x))
    return list_[index + 1 :]
