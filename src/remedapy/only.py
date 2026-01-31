from collections.abc import Callable, Sequence
from typing import TypeVar, overload

T = TypeVar('T')


@overload
def only() -> Callable[[Sequence[T]], T | None]: ...


@overload
def only(array: Sequence[T], /) -> T | None: ...


def only(array: Sequence[T] | None = None, /) -> T | None | Callable[[Sequence[T]], T | None]:
    if array is None:
        return only
    return array[0] if len(array) == 1 else None
