from collections.abc import Callable, Sequence
from typing import Any, TypeVar, overload

from remedapy.local_types import NotSet

Key = str | int
T = TypeVar('T')
U = TypeVar('U')


@overload
def get(data: dict[Key, T], key: Key, /) -> T | None: ...


@overload
def get(data: Sequence[T], key: int, /) -> T | None: ...


@overload
def get(data: dict[Key, T], key: Key, /, default: U) -> T | U: ...


@overload
def get(data: Sequence[T], key: int, /, default: U) -> T | U: ...


@overload
def get(key: int, /, default: U) -> Callable[[dict[int, T] | Sequence[T]], T | U]: ...


@overload
def get(key: str, /, default: U) -> Callable[[dict[str, T]], T | U]: ...
@overload
def get(key: int, /) -> Callable[[dict[int, T] | Sequence[T]], T | None]: ...


@overload
def get(key: str, /) -> Callable[[dict[str, T]], T | None]: ...


def get(*args: Any, default: Any = NotSet) -> Any | None | Callable[[Any], Any]:  # pyright: ignore[reportInconsistentOverload]
    if len(args) == 2:
        data, key = args
    elif len(args) == 1:
        return lambda x: get(x, args[0], default)
    elif len(args) == 3:
        data, key, default = args
    else:  # pragma: no cover
        raise ValueError('get() takes 1, 2 or 3 arguments')
    try:
        return data[key]
    except (KeyError, IndexError):
        if default is not NotSet:
            return default
        return None
