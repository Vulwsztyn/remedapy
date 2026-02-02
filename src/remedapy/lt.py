from collections.abc import Callable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def lt(addend: int | float, /) -> Callable[[int | float], bool]: ...


@overload
def lt(addend: T, /) -> Callable[[T], bool]: ...


@overload
def lt(value: int | float, addend: int | float, /) -> bool: ...


@overload
def lt(value: T, addend: T, /) -> bool: ...


@make_data_last
def lt(
    a: Any,
    b: Any,
    /,
) -> Any:
    return a < b
