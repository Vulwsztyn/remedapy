from collections.abc import Callable
from typing import TypeVar, overload

from remedapy.decorator import make_data_last

T = TypeVar('T')
K = TypeVar('K')
V = TypeVar('V')


@overload
def pull_object(data: list[T], key_fn: Callable[[T], K], v_fn: Callable[[T], V], /) -> dict[K, V]: ...


@overload
def pull_object(key_fn: Callable[[T], K], v_fn: Callable[[T], V], /) -> Callable[[list[T]], dict[K, V]]: ...


@make_data_last
def pull_object(data: list[T], key_fn: Callable[[T], K], v_fn: Callable[[T], V], /) -> dict[K, V]:
    return {key_fn(x): v_fn(x) for x in data}
