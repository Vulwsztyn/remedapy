from collections.abc import Callable, Mapping
from typing import Any, TypeAlias, TypeVar, overload

import remedapy as R
from remedapy.decorator import make_data_last

Key = TypeVar('Key', str, int)
T = TypeVar('T')
Evolver: TypeAlias = Mapping[Key, 'Callable[[Any], Any] | Evolver[Key]']


@overload
def evolve(data: dict[Key, Any], evolver: Evolver[Key], /) -> dict[Key, Any]: ...


@overload
def evolve(evolver: Evolver[Key], /) -> Callable[[dict[Key, Any]], dict[Key, Any]]: ...


@make_data_last
def evolve(data: dict[Key, Any], evolver: Evolver[Key], /) -> dict[Key, Any]:
    result: dict[Key, Any] = {}
    for k, v in data.items():
        if k in evolver:
            if isinstance(evolver[k], dict):
                result[k] = evolve(v, evolver[k])  # pyright: ignore[reportArgumentType]
            elif callable(evolver[k]):
                result[k] = R.apply(v, evolver[k])  # pyright: ignore[reportArgumentType]
            else:  # pragma: no cover - should not happen
                raise TypeError(f'Evolver for key {k} must be a function or a dict')
        else:
            result[k] = v
    return result
