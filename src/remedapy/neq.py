from collections.abc import Callable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def neq(addend: int | float, /) -> Callable[[int | float], bool]: ...


@overload
def neq(addend: T, /) -> Callable[[T], bool]: ...


@overload
def neq(value: int | float, addend: int | float, /) -> bool: ...


@overload
def neq(value: T, addend: T, /) -> bool: ...


@make_data_last
def neq(
    a: Any,
    b: Any,
    /,
) -> Any:
    return a != b
