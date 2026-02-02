import inspect
from collections.abc import Callable, Iterable, Sequence
from typing import TypeVar, cast, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
R = TypeVar('R')


@overload
def map_with_feedback(data: Iterable[T], callbackfn: Callable[[R, T], R], initial_value: R, /) -> Iterable[R]: ...


@overload
def map_with_feedback(callbackfn: Callable[[R, T], R], initial_value: R, /) -> Callable[[Iterable[T]], Iterable[R]]: ...

# TODO: index and whole arr?

@make_data_last
def map_with_feedback(
    data: Iterable[T],
    callbackfn: Callable[[R, T], R],
    initial_value: R,
    /,
) -> Iterable[R]:
    current = initial_value
    for x in data:
        current = callbackfn(current, x)
        yield current
