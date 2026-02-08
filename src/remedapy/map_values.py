import inspect
from collections.abc import Callable
from typing import TypeVar, cast, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key')
V = TypeVar('V')
NewV = TypeVar('NewV')

Fn = Callable[[V, Key], NewV] | Callable[[V], NewV] | Callable[[], NewV]


@overload
def map_values(data: dict[Key, V], fn: Fn[V, Key, NewV], /) -> dict[Key, NewV]: ...


@overload
def map_values(fn: Fn[V, Key, NewV], /) -> Callable[[dict[Key, V]], dict[Key, NewV]]: ...


@make_data_last
def map_values(data: dict[Key, V], fn: Fn[V, Key, NewV], /) -> dict[Key, NewV]:
    sig = inspect.signature(fn)
    param_count = len(sig.parameters.values())
    if param_count > 1:
        fn = cast(Callable[[V, Key], NewV], fn)
        return {key: fn(value, key) for key, value in data.items()}
    elif param_count == 1:
        fn = cast(Callable[[V], NewV], fn)
        return {key: fn(value) for key, value in data.items()}
    else:
        fn = cast(Callable[[], NewV], fn)
        return {key: fn() for key, _ in data.items()}
