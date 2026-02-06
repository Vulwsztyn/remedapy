from collections.abc import Callable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_truthy() -> Callable[[Any], bool]: ...


@overload
def is_truthy(data: Any, /) -> bool: ...


@make_data_last
def is_truthy(data: Any, /) -> bool:
    return bool(data)
