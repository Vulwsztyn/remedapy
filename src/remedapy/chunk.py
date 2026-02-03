from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def chunk(data: Iterable[T], size: int, /) -> Iterable[list[T]]: ...


@overload
def chunk(size: int, /) -> Callable[[Iterable[T]], Iterable[list[T]]]: ...


@make_data_last
def chunk(data: Iterable[T], size: int, /) -> Iterable[list[T]]:
    acc: list[T] = []
    for i in data:
        acc.append(i)
        if len(acc) == size:
            yield acc
            acc = []
    if acc:
        yield acc
