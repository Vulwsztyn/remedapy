from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

from .apply import apply

T = TypeVar('T')
V = TypeVar('V')


@overload
def from_keys(data: Iterable[T], fn: Callable[[T], V] | Callable[[], V], /) -> dict[T, V]: ...


@overload
def from_keys(fn: Callable[[T], V] | Callable[[], V], /) -> Callable[[Iterable[T]], dict[T, V]]: ...


@make_data_last
def from_keys(
    data: Iterable[T],
    fn: Callable[[T], V] | Callable[[], V],
    /,
) -> dict[T, V]:
    return {x: apply(x, fn) for x in data}
