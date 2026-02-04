from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')
K = TypeVar('K')


@overload
def index_by(data: Iterable[T], fn: Callable[[T], K], /) -> dict[K, T]: ...


@overload
def index_by(fn: Callable[[T], K], /) -> Callable[[Iterable[T]], dict[K, T]]: ...


@make_data_last
def index_by(data: Iterable[T], fn: Callable[[T], K], /) -> dict[K, T]:
    result: dict[K, T] = {}
    for d in data:
        result[fn(d)] = d
    return result
