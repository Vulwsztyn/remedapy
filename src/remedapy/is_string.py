from collections.abc import Callable
from typing import Any, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_string() -> Callable[[Any], TypeGuard[str]]: ...


@overload
def is_string(data: Any, /) -> TypeGuard[str]: ...


@make_data_last
def is_string(data: Any, /) -> TypeGuard[str]:
    return isinstance(data, str)
