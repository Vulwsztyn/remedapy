from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
V = TypeVar('V')


@overload
def entries(object: dict[T, V], /) -> Iterable[tuple[T, V]]: ...


@overload
def entries() -> Callable[[dict[T, V]], Iterable[tuple[T, V]]]: ...


@make_data_last
def entries(
    object: dict[T, V],
    /,
) -> Iterable[tuple[T, V]]:
    yield from object.items()
