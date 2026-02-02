from collections.abc import Callable, Iterable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
V = TypeVar('V')


@overload
def values(source: dict[Any, T] | Iterable[T], /) -> Iterable[T]: ...


@overload
def values() -> Callable[[dict[Any, T] | Iterable[T]], Iterable[T]]: ...


@make_data_last
def values(
    source: dict[Any, T] | Iterable[T],
    /,
) -> Iterable[T]:
    if isinstance(source, dict):
        yield from source.values()
    else:
        yield from source
