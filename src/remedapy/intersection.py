from collections import Counter
from collections.abc import Callable, Iterable
from typing import TypeVar, overload

T = TypeVar('T')


@overload
def intersection(
    data: Iterable[T],
    other: Iterable[T],
    /,
) -> Iterable[T]: ...


@overload
def intersection(
    other: Iterable[T],
    /,
) -> Callable[[Iterable[T]], Iterable[T]]: ...


def intersection_helper(
    data: Iterable[T],
    other: Iterable[T],
    /,
) -> Iterable[T]:
    to_keep = Counter(other)
    for i in data:
        if to_keep[i] > 0:
            yield i
            to_keep[i] -= 1


def intersection(
    data: Iterable[T],
    other: Iterable[T] | None = None,
    /,
) -> Iterable[T] | Callable[[Iterable[T]], Iterable[T]]:
    if other is None:
        return lambda x: intersection_helper(x, data)  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType, reportUnknownLambdaType]
    return intersection_helper(data, other)
