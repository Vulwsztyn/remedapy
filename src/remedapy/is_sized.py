from collections.abc import Callable, Sized
from typing import Any, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_sized() -> Callable[[Any], TypeGuard[Sized]]: ...


@overload
def is_sized(data: Any, /) -> TypeGuard[Sized]: ...


@make_data_last
def is_sized(data: Any, /) -> TypeGuard[Sized]:
    return isinstance(data, Sized)
