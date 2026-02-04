from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

Key = str | int
T = TypeVar('T')


@overload
def swap_props(data: dict[Key, T], prop1: Key, prop2: Key, /) -> dict[Key, T]: ...


@overload
def swap_props(prop1: Key, prop2: Key, /) -> Callable[[dict[Key, T]], dict[Key, T]]: ...


@make_data_last
def swap_props(data: dict[Key, T], prop1: Key, prop2: Key, /) -> dict[Key, T]:
    return data | {prop1: data[prop2], prop2: data[prop1]}
