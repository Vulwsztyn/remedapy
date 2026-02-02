from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

K = TypeVar('K')
V = TypeVar('V')


@overload
def invert(tuples: dict[K, V], /) -> dict[V, K]: ...


@overload
def invert() -> Callable[[dict[K, V]], dict[V, K]]: ...


@make_data_last
def invert(
    tuples: dict[K, V],
    /,
) -> dict[V, K]:
    return {v: k for k, v in tuples.items()}
