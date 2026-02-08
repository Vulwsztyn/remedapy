from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', str, int)
T = TypeVar('T')


@overload
def merge(destination: dict[Key, T], source: dict[Key, T], /) -> dict[Key, T]: ...


@overload
def merge(source: dict[Key, T], /) -> Callable[[dict[Key, T]], dict[Key, T]]: ...


@make_data_last
def merge(destination: dict[Key, T], source: dict[Key, T], /) -> dict[Key, T]:
    return destination | source
