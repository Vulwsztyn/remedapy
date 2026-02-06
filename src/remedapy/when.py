from collections.abc import Callable
from typing import ParamSpec, TypeVar, overload

from remedapy.decorator import make_data_last

# TODO: onFalse, args, onTrue with args for map

T = TypeVar('T')
R = TypeVar('R')
P = ParamSpec('P')


@overload
def when(
    data: T,
    predicate: Callable[[T], bool],
    onTrue: Callable[[T], R],
    /,
) -> R | T: ...


@overload
def when(
    predicate: Callable[[T], bool],
    onTrue: Callable[[T], R],
    /,
) -> Callable[[T], R | T]: ...


@make_data_last
def when(
    data: T,
    predicate: Callable[[T], bool],
    onTrue: Callable[[T], R],
    /,
) -> R | T:
    if predicate(data):
        return onTrue(data)
    return data
