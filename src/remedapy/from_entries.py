from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
V = TypeVar('V')


@overload
def from_entries(tuples: Iterable[tuple[T, V]], /) -> dict[T, V]: ...


@overload
def from_entries() -> Callable[[Iterable[tuple[T, V]]], dict[T, V]]: ...


@make_data_last
def from_entries(
    tuples: Iterable[tuple[T, V]],
    /,
) -> dict[T, V]:
    return dict(tuples)
