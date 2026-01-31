from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.local_types import NotSet

T = TypeVar('T')
Fallback = TypeVar('Fallback')


@overload
def default_to(data: T | None, fallback: Fallback, /) -> T | Fallback: ...


@overload
def default_to(fallback: Fallback, /) -> Callable[[T | None], T | Fallback]: ...


def default_to(
    first: T | None | Fallback,
    second: Fallback = NotSet,
) -> T | Fallback | Callable[[T | None], T | Fallback]:
    if second is NotSet:
        return lambda x: default_to(x, first)  # pyright: ignore[reportReturnType]
    data = first
    fallback = second
    return data if data is not None else fallback
