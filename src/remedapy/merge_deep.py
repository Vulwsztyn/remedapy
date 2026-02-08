from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', str, int)
T = TypeVar('T')


@overload
def merge_deep(destination: dict[Key, T], source: dict[Key, T], /) -> dict[Key, T]: ...


@overload
def merge_deep(source: dict[Key, T], /) -> Callable[[dict[Key, T]], dict[Key, T]]: ...


@make_data_last
def merge_deep(destination: dict[Key, T], source: dict[Key, T], /) -> dict[Key, T]:
    result: dict[Key, T] = {}
    for k, v in destination.items():
        if k not in source.keys():
            result[k] = v
        else:
            if not isinstance(v, dict) or not isinstance(source[k], dict):
                result[k] = source[k]
            else:
                result[k] = merge_deep(v, source[k])  # pyright: ignore[reportArgumentType, reportUnknownArgumentType]
    for k, v in source.items():
        if k in destination.keys():
            continue
        result[k] = v
    return result
