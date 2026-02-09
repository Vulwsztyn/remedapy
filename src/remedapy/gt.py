from collections.abc import Callable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
TNum = TypeVar('TNum', int, float)


@overload
def gt(addend: int | float, /) -> Callable[[int | float], bool]: ...


@overload
def gt(addend: T, /) -> Callable[[T], bool]: ...


@overload
def gt(value: int | float, addend: int | float, /) -> bool: ...


@overload
def gt(value: T, addend: T, /) -> bool: ...


@make_data_last
def gt(
    a: Any,
    b: Any,
    /,
) -> Any:
    return a > b
