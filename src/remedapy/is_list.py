from collections.abc import Callable
from typing import Any, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_list() -> Callable[[Any], TypeGuard[list[Any]]]: ...


@overload
def is_list(data: Any, /) -> TypeGuard[list[Any]]: ...


@make_data_last
def is_list(data: Any, /) -> TypeGuard[list[Any]]:
    return isinstance(data, list)
