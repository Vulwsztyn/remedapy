from collections import defaultdict
from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

T = TypeVar('T')
K = TypeVar('K')


@overload
def group_by(data: Iterable[T], fn: Callable[[T], K], /) -> dict[K, list[T]]: ...


@overload
def group_by(data: Iterable[T], fn: Callable[[T], K | None], /) -> dict[K, list[T]]: ...


@overload
def group_by(fn: Callable[[T], K], /) -> Callable[[Iterable[T]], dict[K, list[T]]]: ...


@overload
def group_by(fn: Callable[[T], K | None], /) -> Callable[[Iterable[T]], dict[K, list[T]]]: ...


@make_data_last
def group_by(data: Iterable[T], fn: Callable[[T], K | None], /) -> dict[K, list[T]]:
    result: defaultdict[K, list[T]] = defaultdict(list)
    for d in data:
        if (k := fn(d)) is not None:
            result[k].append(d)
    return dict(result)
