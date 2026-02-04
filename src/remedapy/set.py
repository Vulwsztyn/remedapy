from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', str, int)

T = TypeVar('T')


@overload
def set(data: dict[Key, T], prop: Key, v: T, /) -> dict[Key, T]: ...


@overload
def set(prop: Key, v: T, /) -> Callable[[dict[Key, T]], dict[Key, T]]: ...


@make_data_last
def set(data: dict[Key, T], prop: Key, v: T, /) -> dict[Key, T]:
    return data | {prop: v}
