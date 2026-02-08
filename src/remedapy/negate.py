from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def negate(fn: Callable[[T], bool], /) -> Callable[[T], bool]: ...


@overload
def negate(data: T, fn: Callable[[T], bool], /) -> bool: ...


@make_data_last
def negate(data: T, fn: Callable[[T], bool], /) -> bool:
    return not fn(data)
