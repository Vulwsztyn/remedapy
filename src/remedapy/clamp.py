from collections.abc import Callable
from typing import TypeVar, overload

import remedapy as R

TNum = TypeVar('TNum', int, float)


@overload
def clamp(data: int, /, min: int, max: int) -> int: ...
@overload
def clamp(data: int, /, *, max: int) -> int: ...
@overload
def clamp(data: int, /, *, min: int) -> int: ...
@overload
def clamp(min: int, max: int, /) -> Callable[[TNum], TNum]: ...
@overload
def clamp(*, min: int) -> Callable[[TNum], TNum]: ...
@overload
def clamp(*, max: int) -> Callable[[TNum], TNum]: ...


@overload
def clamp(data: int | float, /, min: int | float, max: int | float) -> int | float: ...
@overload
def clamp(data: int | float, /, *, max: int | float) -> int | float: ...
@overload
def clamp(data: int | float, /, *, min: int | float) -> int | float: ...
@overload
def clamp(min: int | float, max: int | float, /) -> Callable[[int | float], int | float]: ...
@overload
def clamp(*, min: int | float) -> Callable[[int | float], int | float]: ...
@overload
def clamp(*, max: int | float) -> Callable[[int | float], int | float]: ...


# TODO: float (everything can be float, sicne ints will catch upper)


def clamp(*args: int | float, **kwargs: int | float) -> int | float | Callable[[int | float], int | float]:  # pyright: ignore[reportInconsistentOverload]
    if len(args) == 2 and not kwargs:
        return lambda x: clamp(x, *args)
    if not args:
        return lambda x: clamp(x, **kwargs)
    data = args[0]
    min_val = kwargs.get('min') or R.get(args, 1)
    max_val = kwargs.get('max') or R.get(args, 2)  # pyright: ignore
    if min_val is not None and data < min_val:
        return min_val  # pyright: ignore
    if max_val is not None and data > max_val:
        return max_val  # pyright: ignore
    return data  # pyright: ignore
