from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
U = TypeVar('U')


@overload
def reduce(data: Iterable[T], callbackfn: Callable[[U, T], U], initial_value: U, /) -> U: ...


@overload
def reduce(callbackfn: Callable[[U, T], U], initial_value: U, /) -> Callable[[Iterable[T]], U]: ...


# TODO: I think rename to fold and remove initial from here
@make_data_last
def reduce(
    data: Iterable[T],
    callbackfn: Callable[[U, T], U],
    initial_value: U,
    /,
) -> U:
    for item in data:
        initial_value = callbackfn(initial_value, item)
    return initial_value
