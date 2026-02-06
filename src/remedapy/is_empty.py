from collections.abc import Callable
from typing import Any, Literal, Never, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
Empty = list[Never] | Literal[''] | tuple[()] | dict[Never, Never] | set[Never]


@overload
def is_empty() -> Callable[[Any], TypeGuard[Empty]]: ...


@overload
def is_empty(data: Any, /) -> TypeGuard[Empty]: ...


@make_data_last
def is_empty(data: Any, /) -> TypeGuard[Empty]:
    return data in [[], '', (), {}, set()]  # pyright: ignore[reportUnhashable]
