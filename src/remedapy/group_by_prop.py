from collections import defaultdict
from collections.abc import Callable, Iterable
from typing import TypeVar, overload

from .decorator import make_data_last

K = TypeVar('K')
V = TypeVar('V')


@overload
def group_by_prop(data: Iterable[dict[K, V]], prop: K, /) -> dict[V, list[dict[K, V]]]: ...


@overload
def group_by_prop(prop: K, /) -> Callable[[Iterable[dict[K, V]]], dict[V, list[dict[K, V]]]]: ...


@make_data_last
def group_by_prop(data: Iterable[dict[K, V]], prop: K, /) -> dict[V, list[dict[K, V]]]:
    result: defaultdict[V, list[dict[K, V]]] = defaultdict(list)
    for d in data:
        if (k := d.get(prop)) is not None:
            result[k].append(d)
    return dict(result)
