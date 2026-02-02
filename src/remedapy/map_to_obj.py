from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
K = TypeVar('K')
V = TypeVar('V')


@overload
def map_to_obj(data: Iterable[T], fn: Callable[[T], tuple[K, V]], /) -> dict[K, V]: ...


@overload
def map_to_obj(fn: Callable[[T], tuple[K, V]], /) -> Callable[[Iterable[T]], dict[K, V]]: ...


@make_data_last
def map_to_obj(
    data: Iterable[T],
    fn: Callable[[T], tuple[K, V]],
    /,
) -> dict[K, V]:
    return dict(fn(x) for x in data)
