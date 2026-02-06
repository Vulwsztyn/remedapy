from collections.abc import Callable
from typing import Any, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_bool() -> Callable[[Any], TypeGuard[bool]]: ...


@overload
def is_bool(data: Any, /) -> TypeGuard[bool]: ...


@make_data_last
def is_bool(data: Any, /) -> TypeGuard[bool]:
    return isinstance(data, bool)
