from collections.abc import Callable
from typing import Any, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_float() -> Callable[[Any], TypeGuard[float]]: ...


@overload
def is_float(data: Any, /) -> TypeGuard[float]: ...


@make_data_last
def is_float(data: Any, /) -> TypeGuard[float]:
    return isinstance(data, float)
