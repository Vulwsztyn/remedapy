from collections.abc import Callable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def ge(addend: int | float, /) -> Callable[[int | float], bool]: ...


@overload
def ge(addend: T, /) -> Callable[[T], bool]: ...


@overload
def ge(value: int | float, addend: int | float, /) -> bool: ...


@overload
def ge(value: T, addend: T, /) -> bool: ...


@make_data_last
def ge(
    a: Any,
    b: Any,
    /,
) -> Any:
    return a >= b
