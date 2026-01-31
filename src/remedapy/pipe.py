from collections.abc import Callable
from typing import Any, TypeVar, overload

A = TypeVar('A')
B = TypeVar('B')
C = TypeVar('C')


@overload
def pipe(a: A, b: Callable[[A], B], /) -> B: ...
@overload
def pipe(a: A, b: Callable[[A], B], c: Callable[[B], C], /) -> C: ...


@overload
def pipe(b: Callable[[A], B], /) -> Callable[[A], B]: ...


@overload
def pipe(b: Callable[[A], B], c: Callable[[B], C], /) -> Callable[[A], C]: ...


def pipe(*args: Any) -> Any:  # pyright: ignore[reportExplicitAny, reportAny]
    x = args[0]  # pyright: ignore[reportAny]
    if callable(x):  # pyright: ignore[reportAny]
        return lambda a: pipe(a, *args)  # pyright: ignore[reportUnknownVariableType, reportAny, reportUnknownLambdaType, reportUnknownArgumentType]
    for fn in args[1:]:  # pyright: ignore[reportAny]
        x = fn(x)  # pyright: ignore[reportAny]
    return x  # pyright: ignore[reportAny]
