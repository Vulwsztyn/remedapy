from collections.abc import Callable, Iterable
from typing import TypeVar, cast, overload

T = TypeVar('T')


@overload
def any_pass(data: T, fns: Iterable[Callable[[T], bool]], /) -> bool: ...


@overload
def any_pass(fns: Iterable[Callable[[T], bool]], /) -> Callable[[T], bool]: ...


def any_pass(
    data: T | Iterable[Callable[[T], bool]],
    fns: Iterable[Callable[[T], bool]] | None = None,
    /,
) -> bool | Callable[[T], bool]:
    if fns is None:
        data = cast(Iterable[Callable[[T], bool]], data)
        return lambda value: any_pass(value, data)
    data = cast(T, data)
    for fn in fns:
        if fn(data):
            return True
    return False
