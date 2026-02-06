from collections.abc import Callable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def le(addend: int | float, /) -> Callable[[int | float], bool]: ...


@overload
def le(addend: T, /) -> Callable[[T], bool]: ...


@overload
def le(value: int | float, addend: int | float, /) -> bool: ...


@overload
def le(value: T, addend: T, /) -> bool: ...


@make_data_last
def le(
    a: Any,
    b: Any,
    /,
) -> Any:
    return a <= b
