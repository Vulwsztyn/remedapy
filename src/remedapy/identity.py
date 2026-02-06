from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def identity(x: T, /) -> T: ...


@overload
def identity() -> Callable[[T], T]: ...


@make_data_last
def identity(x: T, /) -> T:
    return x
