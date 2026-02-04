from collections.abc import Callable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', str, int)
T = TypeVar('T')


@overload
def set_path(data: dict[Key, T], path: list[int | str], v: Any, /) -> dict[Key, T]: ...


@overload
def set_path(path: list[int | str], v: Any, /) -> Callable[[dict[Key, T]], dict[Key, T]]: ...


def _set_path_helper(data: dict[Key, T], path: list[int | str], v: Any, /) -> Any:
    if not path:
        return v
    return data | {path[0]: _set_path_helper(data[path[0]], path[1:], v)}  # pyright: ignore[reportArgumentType]


@make_data_last
def set_path(data: dict[Key, T], path: list[int | str], v: Any, /) -> dict[Key, T]:
    return _set_path_helper(data, path, v)
