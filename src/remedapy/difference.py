from collections import Counter
from collections.abc import Callable, Iterable
from typing import TypeVar, overload

T = TypeVar('T')


@overload
def difference(
    data: Iterable[T],
    other: Iterable[T],
    /,
) -> Iterable[T]: ...


@overload
def difference(
    other: Iterable[T],
    /,
) -> Callable[[Iterable[T]], Iterable[T]]: ...


def difference_helper(
    data: Iterable[T],
    other: Iterable[T],
    /,
) -> Iterable[T]:
    to_omit = Counter(other)
    for i in data:
        if to_omit[i] > 0:
            to_omit[i] -= 1
        else:
            yield i


def difference(
    data: Iterable[T],
    other: Iterable[T] | None = None,
    /,
) -> Iterable[T] | Callable[[Iterable[T]], Iterable[T]]:
    if other is None:
        return lambda x: difference_helper(x, data)  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType, reportUnknownLambdaType]
    return difference_helper(data, other)
