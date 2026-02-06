from collections.abc import Callable
from typing import Any, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_number() -> Callable[[Any], TypeGuard[int | float]]: ...


@overload
def is_number(data: Any, /) -> TypeGuard[int | float]: ...


@make_data_last
def is_number(data: Any, /) -> TypeGuard[int | float]:
    return isinstance(data, (int, float))
