from collections.abc import Callable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def eq(addend: int | float, /) -> Callable[[int | float], bool]: ...


@overload
def eq(addend: T, /) -> Callable[[T], bool]: ...


@overload
def eq(value: int | float, addend: int | float, /) -> bool: ...


@overload
def eq(value: T, addend: T, /) -> bool: ...


@make_data_last
def eq(
    a: Any,
    b: Any,
    /,
) -> Any:
    return a == b
