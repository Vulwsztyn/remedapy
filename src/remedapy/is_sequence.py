from collections.abc import Callable, Iterable, Sequence
from typing import Any, TypeGuard, TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')


@overload
def is_sequence() -> Callable[[Any], TypeGuard[Sequence[Any]]]: ...


@overload
def is_sequence(data: Iterable[T], /) -> TypeGuard[Sequence[T]]: ...


@overload
def is_sequence(data: Any, /) -> TypeGuard[Sequence[Any]]: ...


@make_data_last
def is_sequence(data: Any, /) -> TypeGuard[Sequence[Any]]:
    return isinstance(data, Sequence)
