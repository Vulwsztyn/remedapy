from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def first() -> Callable[[Iterable[T]], T | None]: ...


@overload
def first(array: Iterable[T], /) -> T | None: ...


@make_data_last
def first(array: Iterable[T], /) -> T | None:
    x = next(iter(array), None)
    return x
