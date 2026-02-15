from collections.abc import Callable, Iterable
from typing import TypeVar, cast, overload

T = TypeVar('T')


@overload
def all_pass(data: T, fns: Iterable[Callable[[T], bool]], /) -> bool: ...


@overload
def all_pass(fns: Iterable[Callable[[T], bool]], /) -> Callable[[T], bool]: ...


def all_pass(
    data: T | Iterable[Callable[[T], bool]],
    fns: Iterable[Callable[[T], bool]] | None = None,
    /,
) -> bool | Callable[[T], bool]:
    """
    Determines whether all predicates return true for the input data.

    TODO.
    """
    if fns is None:
        data = cast(Iterable[Callable[[T], bool]], data)
        return lambda value: all_pass(value, data)
    data = cast(T, data)
    for fn in fns:
        if not fn(data):
            return False
    return True
