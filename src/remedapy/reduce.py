from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def reduce(data: Iterable[T], callbackfn: Callable[[T, T], T], /) -> T: ...


@overload
def reduce(callbackfn: Callable[[T, T], T], /) -> Callable[[Iterable[T]], T]: ...


@make_data_last
def reduce(
    data: Iterable[T],
    callbackfn: Callable[[T, T], T],
    /,
) -> T:
    it = iter(data)
    initial_value = next(it)
    for item in it:
        initial_value = callbackfn(initial_value, item)
    return initial_value
