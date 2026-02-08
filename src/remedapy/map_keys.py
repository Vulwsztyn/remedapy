import inspect
from collections.abc import Callable
from typing import TypeVar, cast, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key')
V = TypeVar('V')
NewKey = TypeVar('NewKey')

Fn = Callable[[Key, V], NewKey] | Callable[[Key], NewKey] | Callable[[], NewKey]


@overload
def map_keys(data: dict[Key, V], fn: Fn[Key, V, NewKey], /) -> dict[NewKey, V]: ...


@overload
def map_keys(fn: Fn[Key, V, NewKey], /) -> Callable[[dict[Key, V]], dict[NewKey, V]]: ...


@make_data_last
def map_keys(data: dict[Key, V], fn: Fn[Key, V, NewKey], /) -> dict[NewKey, V]:
    sig = inspect.signature(fn)
    param_count = len(sig.parameters.values())
    if param_count > 1:
        fn = cast(Callable[[Key, V], NewKey], fn)
        return {fn(key, value): value for key, value in data.items()}
    elif param_count == 1:
        fn = cast(Callable[[Key], NewKey], fn)
        return {fn(key): value for key, value in data.items()}
    else:
        fn = cast(Callable[[], NewKey], fn)
        return {fn(): value for _, value in data.items()}
