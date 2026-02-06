from collections.abc import Callable
from typing import Any, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_int() -> Callable[[Any], TypeGuard[int]]: ...


@overload
def is_int(data: Any, /) -> TypeGuard[int]: ...


@make_data_last
def is_int(data: Any, /) -> TypeGuard[int]:
    return isinstance(data, int)
