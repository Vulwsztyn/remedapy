from collections.abc import Callable
from typing import ParamSpec, TypeVar, cast

from remedapy.local_types import NotSet

P = ParamSpec('P')
T = TypeVar('T')


def once(fn: Callable[P, T], /) -> Callable[P, T]:
    value: T | object = NotSet

    def returned(*args: P.args, **kwargs: P.kwargs) -> T:
        nonlocal value
        if value is NotSet:
            value = fn(*args, **kwargs)
        return cast(T, value)

    return returned
