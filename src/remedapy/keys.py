from collections.abc import Callable, Iterable
from typing import Any, TypeVar, overload

from remedapy.decorator import make_data_last
from remedapy.length import length

T = TypeVar('T')
V = TypeVar('V')


@overload
def keys(source: dict[str | int, Any] | Iterable[Any], /) -> Iterable[str]: ...


@overload
def keys() -> Callable[[dict[str | int, Any] | Iterable[Any]], Iterable[str]]: ...


@make_data_last
def keys(
    source: dict[str | int, Any] | Iterable[Any],
    /,
) -> Iterable[str]:
    # TODO: int
    if isinstance(source, dict):
        return (str(k) for k in source.keys())
    return (str(x) for x in range(length(source)))
