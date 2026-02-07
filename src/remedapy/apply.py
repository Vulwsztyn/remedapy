import inspect
from collections.abc import Callable
from typing import TypeVar, overload

T = TypeVar('T')
R = TypeVar('R')

ToApply = Callable[[T], R] | Callable[[], R]


@overload
def apply(data: T, fn: ToApply[T, R], /) -> R: ...


@overload
def apply(fn: ToApply[T, R], /) -> Callable[[T], R]: ...


@overload
def apply(data: T, /) -> Callable[[ToApply[T, R]], R]: ...


def apply(
    data: T | ToApply[T, R],
    fn: ToApply[T, R] | None = None,
    /,
) -> R | Callable[[T], R]:
    if fn is None:
        if isinstance(data, Callable):
            return lambda x: apply(x, data)  # pyright: ignore[reportUnknownArgumentType]
        else:
            return lambda x: apply(data, x)  # pyright: ignore[reportUnknownLambdaType, reportArgumentType]
    sig = inspect.signature(fn)
    param_count = len(sig.parameters.values())
    return fn(data) if param_count > 0 else fn()  # pyright: ignore[reportUnknownVariableType, reportCallIssue, reportArgumentType]
