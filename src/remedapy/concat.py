from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')


@overload
def concat(data: Iterable[T], other: Iterable[U], /) -> Iterable[T | U]: ...


@overload
def concat(other: Iterable[U], /) -> Callable[[Iterable[T]], Iterable[T | U]]: ...


@make_data_last
def concat(
    data: Iterable[T],
    other: Iterable[U],
    /,
) -> Iterable[T | U]:
    yield from data
    yield from other
