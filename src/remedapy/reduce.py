from collections.abc import Callable, Iterable
from typing import TypeVar, cast, overload

T = TypeVar('T')
U = TypeVar('U')


@overload
def reduce(data: Iterable[T], callbackfn: Callable[[U, T], U], initial_value: U, /) -> U: ...


@overload
def reduce(callbackfn: Callable[[U, T], U], initial_value: U, /) -> Callable[[Iterable[T]], U]: ...


# TODO: I think rename to fold and remove initial from here
def reduce(
    param1: Iterable[T] | Callable[[U, T], U],
    param2: Callable[[U, T], U] | U,
    param3: U | None = None,
    /,
) -> U | Callable[[Iterable[T]], U]:
    if param3 is None:
        callbackfn = cast(Callable[[U, T], U], param1)
        initial_value = cast(U, param2)
        return lambda x: reduce(x, callbackfn, initial_value)
    data = cast(Iterable[T], param1)
    callbackfn = cast(Callable[[U, T], U], param2)
    initial_value = param3
    for item in data:
        initial_value = callbackfn(initial_value, item)
    return initial_value
