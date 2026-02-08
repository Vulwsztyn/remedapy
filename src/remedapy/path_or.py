from collections.abc import Callable, Iterable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', str, int)
T = TypeVar('T')


@overload
def path_or(data: dict[Key, Any], path: Iterable[str | int], default: T, /) -> T | Any: ...


@overload
def path_or(path: Iterable[str | int], default: T, /) -> Callable[[dict[Key, Any]], T | Any]: ...


@make_data_last
def path_or(data: dict[Key, Any], path: Iterable[str | int], default: T, /) -> T | Any:
    current = data
    for i in path:
        try:
            current = current[i]  # pyright: ignore[reportArgumentType]
        except (KeyError, IndexError):
            return default
    return current
