from collections.abc import Callable
from typing import Any, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_none() -> Callable[[Any], TypeGuard[None]]: ...


@overload
def is_none(data: Any, /) -> TypeGuard[None]: ...


@make_data_last
def is_none(data: Any, /) -> TypeGuard[None]:
    return data is None
