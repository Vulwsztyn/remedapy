from collections.abc import Callable
from typing import TypeVar, cast, overload

A = TypeVar('A')
B = TypeVar('B')


@overload
def pipe(a: A, b: Callable[[A], B], /) -> B: ...


@overload
def pipe(b: Callable[[A], B], /) -> Callable[[A], B]: ...


def pipe(a: A | Callable[[A], B], b: Callable[[A], B] | None = None, /) -> B | Callable[[A], B]:
    if b is None:
        a = cast(Callable[[A], B], a)
        return a
    a = cast(A, a)
    return b(a)
