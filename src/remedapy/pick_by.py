import inspect
from collections.abc import Callable
from typing import TypeVar, cast, overload

from remedapy.decorator import make_data_last

Key = TypeVar('Key', str, int)
T = TypeVar('T')

Predicate = Callable[[T, Key], bool] | Callable[[T], bool] | Callable[[], bool]


@overload
def pick_by(data: dict[Key, T], predicate: Predicate[T, Key], /) -> dict[Key, T]: ...


@overload
def pick_by(predicate: Predicate[T, Key], /) -> Callable[[dict[Key, T]], dict[Key, T]]: ...


@make_data_last
def pick_by(data: dict[Key, T], predicate: Predicate[T, Key], /) -> dict[Key, T]:
    sig = inspect.signature(predicate)
    param_count = len(sig.parameters.values())
    if param_count > 1:
        predicate = cast(Callable[[T, Key], bool], predicate)
        return {k: v for k, v in data.items() if predicate(v, k)}
    elif param_count == 1:
        predicate = cast(Callable[[T], bool], predicate)
        return {k: v for k, v in data.items() if predicate(v)}
    else:
        predicate = cast(Callable[[], bool], predicate)
        return {k: v for k, v in data.items() if predicate()}
