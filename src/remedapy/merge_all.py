from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', bound=str | int)
T = TypeVar('T')


@overload
def merge_all() -> Callable[[Iterable[dict[Key, T]]], dict[Key, T]]: ...


@overload
def merge_all(array: Iterable[dict[Key, T]], /) -> dict[Key, T]: ...


@make_data_last
def merge_all(array: Iterable[dict[Key, T]], /) -> dict[Key, T]:
    result: dict[Key, T] = {}
    for d in array:
        result.update(d)
    return result
